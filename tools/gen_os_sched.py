#!/usr/bin/env python3
"""操作系统：调度 3 篇 + 同步互斥 3 篇。"""
from pagegen import write, fig

# 页内第二张图：手写 SVG（pagegen.fig 只支持单行方块流程图）。
# 注意 <figure> 内部不能有空行，check.py 会校验。
FIG_MLFQ = '''<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：多级反馈队列的降级与升级规则">
<text class="th" x="380" y="34" text-anchor="middle">多级反馈队列：降级靠用完时间片，升级靠等太久</text>
<text class="ts" x="40" y="78" dominant-baseline="middle">新进程</text>
<line class="l" x1="105" y1="78" x2="155" y2="78" marker-end="url(#arr)"/>
<rect class="b4" x="160" y="60" width="400" height="36" rx="7"/>
<text class="ts" x="360" y="78" text-anchor="middle" dominant-baseline="middle">Q1 高优先级 · 时间片 10ms</text>
<rect class="b3" x="160" y="104" width="400" height="36" rx="7"/>
<text class="ts" x="360" y="122" text-anchor="middle" dominant-baseline="middle">Q2 中优先级 · 时间片 20ms</text>
<rect class="b2" x="160" y="148" width="400" height="36" rx="7"/>
<text class="ts" x="360" y="166" text-anchor="middle" dominant-baseline="middle">Q3 低优先级 · 时间片 40ms / FCFS</text>
<line class="la" x1="140" y1="166" x2="140" y2="92" marker-end="url(#arr-a)"/>
<text class="ts" x="40" y="130" dominant-baseline="middle">等太久 → 升级</text>
<line class="la" x1="565" y1="78" x2="592" y2="100" marker-end="url(#arr-a)"/>
<line class="la" x1="565" y1="122" x2="592" y2="144" marker-end="url(#arr-a)"/>
<text class="ts" x="600" y="110" dominant-baseline="middle">用完时间片降级</text>
<rect class="bg" x="40" y="196" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="214" text-anchor="middle" dominant-baseline="middle">短作业在高优先级队列很快跑完，长作业逐级下沉，兼顾响应和吞吐</text>
<text class="ts" x="380" y="234" text-anchor="middle" dominant-baseline="middle">aging 防止长作业饿死——这正是它比纯优先级调度好的地方</text>
</svg>
<figcaption>图 2：不需要预知运行时间，靠"跑得久就降级"自动识别长作业</figcaption>
</figure>'''

FIG_EDF_RMS = '''<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 2：RMS 按周期静态定优先级，EDF 按截止期动态定优先级">
<text class="th" x="380" y="34" text-anchor="middle">EDF 与 RMS：优先级按什么定</text>
<rect class="bg" x="40" y="56" width="330" height="110" rx="10"/>
<text class="th" x="205" y="76" text-anchor="middle">RMS 静态</text>
<rect class="b2" x="60" y="90" width="290" height="30" rx="7"/>
<text class="ts" x="205" y="105" text-anchor="middle" dominant-baseline="middle">周期越短，优先级越高</text>
<rect class="b2" x="60" y="128" width="290" height="30" rx="7"/>
<text class="ts" x="205" y="143" text-anchor="middle" dominant-baseline="middle">优先级固定不变</text>
<rect class="bg" x="390" y="56" width="330" height="110" rx="10"/>
<text class="th" x="555" y="76" text-anchor="middle">EDF 动态</text>
<rect class="b3" x="410" y="90" width="290" height="30" rx="7"/>
<text class="ts" x="555" y="105" text-anchor="middle" dominant-baseline="middle">截止期越近，优先级越高</text>
<rect class="b3" x="410" y="128" width="290" height="30" rx="7"/>
<text class="ts" x="555" y="143" text-anchor="middle" dominant-baseline="middle">每次调度重新判断</text>
<rect class="bg" x="40" y="178" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="196" text-anchor="middle" dominant-baseline="middle">RMS 实现简单、可预测，但 CPU 利用率上限约 69%</text>
<text class="ts" x="380" y="216" text-anchor="middle" dominant-baseline="middle">EDF 理论上能到 100%，代价是实现复杂、过载时行为难预测</text>
</svg>
<figcaption>图 2：静态优先级换可预测性，动态优先级换利用率</figcaption>
</figure>'''

FIG_GANTT = '''<figure class="fig">
<svg viewBox="0 0 760 260" class="dg" role="img" aria-label="图 2：甘特图上周转时间、等待时间与服务时间的位置">
<text class="th" x="380" y="34" text-anchor="middle">甘特图上的四个指标</text>
<line class="la" x1="160" y1="80" x2="400" y2="80" marker-end="url(#arr-a)"/>
<text class="ta" x="280" y="66" text-anchor="middle">周转时间 = 完成 - 到达</text>
<rect class="b2" x="60" y="100" width="140" height="36" rx="7"/>
<text class="tm" x="130" y="118" text-anchor="middle" dominant-baseline="middle">P1</text>
<rect class="b3" x="200" y="100" width="200" height="36" rx="7"/>
<text class="tm" x="300" y="118" text-anchor="middle" dominant-baseline="middle">P2</text>
<rect class="b2" x="400" y="100" width="160" height="36" rx="7"/>
<text class="tm" x="480" y="118" text-anchor="middle" dominant-baseline="middle">P3</text>
<rect class="b5" x="560" y="100" width="140" height="36" rx="7"/>
<text class="tm" x="630" y="118" text-anchor="middle" dominant-baseline="middle">P4</text>
<line class="l" x1="60" y1="150" x2="720" y2="150"/>
<line class="ld" x1="160" y1="90" x2="160" y2="180"/>
<line class="ld" x1="400" y1="90" x2="400" y2="180"/>
<text class="tm" x="60" y="168" text-anchor="middle">0</text>
<text class="tm" x="200" y="168" text-anchor="middle">4</text>
<text class="tm" x="560" y="168" text-anchor="middle">15</text>
<text class="tm" x="700" y="168" text-anchor="middle">19</text>
<line class="l" x1="160" y1="196" x2="200" y2="196"/>
<text class="ts" x="180" y="212" text-anchor="middle">等待</text>
<line class="l" x1="200" y1="196" x2="400" y2="196"/>
<text class="ts" x="300" y="212" text-anchor="middle">运行（服务时间）</text>
<rect class="bg" x="40" y="222" width="680" height="32" rx="9"/>
<text class="ts" x="380" y="238" text-anchor="middle" dominant-baseline="middle">等待时间 = 周转时间 - 服务时间，别把服务时间当周转时间</text>
</svg>
<figcaption>图 2：周转从"到达"算起，不是从"开始运行"算起</figcaption>
</figure>'''

FIG_CRITICAL_SECTION = '''<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：临界区代码的四段结构与各段职责">
<text class="th" x="380" y="34" text-anchor="middle">临界区的四段结构</text>
<rect class="b3" x="180" y="56" width="400" height="32" rx="7"/>
<text class="ts" x="380" y="72" text-anchor="middle" dominant-baseline="middle">进入区 — 申请许可</text>
<text class="ts" x="600" y="72" dominant-baseline="middle">互斥在这里保证</text>
<rect class="b4" x="180" y="92" width="400" height="32" rx="7"/>
<text class="ts" x="380" y="108" text-anchor="middle" dominant-baseline="middle">临界区 — 访问共享资源</text>
<text class="ts" x="600" y="108" dominant-baseline="middle">必须尽量短</text>
<rect class="b3" x="180" y="128" width="400" height="32" rx="7"/>
<text class="ts" x="380" y="144" text-anchor="middle" dominant-baseline="middle">退出区 — 释放许可</text>
<text class="ts" x="600" y="144" dominant-baseline="middle">漏了就死锁</text>
<rect class="b2" x="180" y="164" width="400" height="32" rx="7"/>
<text class="ts" x="380" y="180" text-anchor="middle" dominant-baseline="middle">剩余区 — 其他代码</text>
<text class="ts" x="600" y="180" dominant-baseline="middle">不能影响别人</text>
<rect class="bg" x="40" y="202" width="680" height="32" rx="9"/>
<text class="ts" x="380" y="218" text-anchor="middle" dominant-baseline="middle">四项要求：互斥、前进、有限等待、临界区外不干扰</text>
</svg>
<figcaption>图 2：四项要求各管一段——缺哪一项，就是哪一段写错了</figcaption>
</figure>'''

FIG_SEM_MONITOR = '''<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 2：信号量由程序员保证互斥，管程由语言保证互斥">
<text class="th" x="380" y="34" text-anchor="middle">信号量 vs 管程：谁来保证互斥</text>
<rect class="bg" x="40" y="56" width="330" height="110" rx="10"/>
<text class="th" x="205" y="76" text-anchor="middle">信号量</text>
<rect class="b3" x="60" y="90" width="290" height="30" rx="7"/>
<text class="ts" x="205" y="105" text-anchor="middle" dominant-baseline="middle">P/V 由程序员自己写</text>
<rect class="b4" x="60" y="128" width="290" height="30" rx="7"/>
<text class="ts" x="205" y="143" text-anchor="middle" dominant-baseline="middle">写漏一个就死锁</text>
<rect class="bg" x="390" y="56" width="330" height="110" rx="10"/>
<text class="th" x="555" y="76" text-anchor="middle">管程</text>
<rect class="b2" x="410" y="90" width="290" height="30" rx="7"/>
<text class="ts" x="555" y="105" text-anchor="middle" dominant-baseline="middle">互斥由编译器/语言保证</text>
<rect class="b2" x="410" y="128" width="290" height="30" rx="7"/>
<text class="ts" x="555" y="143" text-anchor="middle" dominant-baseline="middle">只需关心条件变量</text>
<rect class="bg" x="40" y="178" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="196" text-anchor="middle" dominant-baseline="middle">信号量灵活但容易错：P 的顺序、V 的遗漏都会出问题</text>
<text class="ts" x="380" y="216" text-anchor="middle" dominant-baseline="middle">管程把互斥变成语言特性，Java 的 synchronized 就是这个思路</text>
</svg>
<figcaption>图 2：管程不是更强大，是把容易写错的那部分交给了编译器</figcaption>
</figure>'''

FIG_PRODUCER_CONSUMER = '''<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：生产者消费者的三个信号量，以及 P 操作顺序颠倒导致死锁">
<text class="th" x="380" y="34" text-anchor="middle">生产者—消费者：三个信号量的分工</text>
<rect class="b2" x="40" y="60" width="210" height="60" rx="9"/>
<text class="tb" x="145" y="80" text-anchor="middle" dominant-baseline="middle">mutex = 1</text>
<text class="ts" x="145" y="102" text-anchor="middle" dominant-baseline="middle">缓冲区互斥</text>
<rect class="b3" x="275" y="60" width="210" height="60" rx="9"/>
<text class="tb" x="380" y="80" text-anchor="middle" dominant-baseline="middle">empty = n</text>
<text class="ts" x="380" y="102" text-anchor="middle" dominant-baseline="middle">还有几个空位</text>
<rect class="b5" x="510" y="60" width="210" height="60" rx="9"/>
<text class="tb" x="615" y="80" text-anchor="middle" dominant-baseline="middle">full = 0</text>
<text class="ts" x="615" y="102" text-anchor="middle" dominant-baseline="middle">已有几个产品</text>
<rect class="bg" x="40" y="132" width="330" height="86" rx="10"/>
<text class="th" x="205" y="152" text-anchor="middle">正确顺序</text>
<text class="tm" x="205" y="176" text-anchor="middle" dominant-baseline="middle">P(empty); P(mutex);</text>
<text class="tm" x="205" y="198" text-anchor="middle" dominant-baseline="middle">V(mutex); V(full);</text>
<rect class="bg" x="390" y="132" width="330" height="86" rx="10"/>
<text class="th" x="555" y="152" text-anchor="middle">颠倒 → 死锁</text>
<text class="tm" x="555" y="176" text-anchor="middle" dominant-baseline="middle">P(mutex); P(empty);</text>
<text class="ta" x="555" y="198" text-anchor="middle" dominant-baseline="middle">占着锁等空位</text>
<text class="ts" x="380" y="238" text-anchor="middle">先同步（empty/full）后互斥（mutex），顺序不能反</text>
</svg>
<figcaption>图 2：互斥信号量一定在最内层——这是所有经典同步题的通用规则</figcaption>
</figure>'''

write(
 'scheduling/algorithms','进阶',['调度算法','FCFS','SJF','RR','优先级'],
 'FCFS、SJF、优先级与轮转调度的规则、优缺点与典型计算，理解抢占与非抢占的差异。',
 '调度算法',
 ['调度算法决定「下一个运行哪个进程」，目标通常是低延迟、高吞吐与公平。',
  'FCFS 简单但短任务可能等很久；SJF 平均等待时间最优但需要预知运行时间。',
  'RR 用时间片保证响应；优先级调度要处理饥饿与优先级反转。'],
 [
  ('## 一、算法对比',
   '| 算法 | 抢占 | 特点 | 问题 |\n| --- | --- | --- | --- |\n'
   '| FCFS | 否 | 简单公平 | 短作业等待长（护航效应） |\n'
   '| SJF | 可/否 | 平均等待最小 | 需预知时长，长作业饥饿 |\n'
   '| 优先级 | 可/否 | 灵活 | 低优先级饥饿 |\n'
   '| RR | 是 | 响应快 | 时间片难选 |\n'
   '| 多级反馈队列 | 是 | 综合好 | 参数多 |'),
  ('## 二、时间片选择',
   '时间片过大 → 退化为 FCFS，响应慢；时间片过小 → 切换开销占比高。\n\n'
   '经验：略大于一次典型交互所需 CPU 时间。'),
  ('## 三、多级反馈队列',
   '多个就绪队列，优先级从高到低；新进程入高优先级队列，时间片用完降级；等待太久可升级（aging）。\n\n'
   + FIG_MLFQ + '\n\n'
   '> [!TIP] 为什么它好用\n'
   '> 短作业在高优先级队列里很快跑完，长作业逐级下沉不霸占 CPU。'
   '**而且它不需要预知运行时间**——这正是 SJF 做不到的：SJF 要你事先知道每个作业要跑多久，'
   '多级反馈队列则靠"跑得久就降级"自动把长作业识别出来。\n'
   '> aging（等太久升级）是防饿死的关键，少了它就退化成会饿死低优先级的普通优先级调度。'),
  ('## 四、性能指标',
   '```text\n周转时间 = 完成时刻 - 到达时刻\n带权周转 = 周转时间 / 服务时间\n等待时间 = 周转时间 - 服务时间\n响应比 = (等待 + 服务) / 服务\n```'),
 ],
 fig([(25,66,125,44,'就绪队列','按策略排序','b1'),(175,66,125,44,'选择','调度算法','b2'),
      (325,66,125,44,'分配 CPU','时间片/运行','b3'),(475,66,125,44,'事件','阻塞/完成','b5'),
      (625,66,110,44,'重新调度','回到队列','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：调度的基本循环',
     head='调度算法是策略，队列是数据结构',
     foot='周转=完成-到达 · 等待=周转-服务'),
 ('抢占与非抢占',
  ['非抢占：进程运行到结束或阻塞才让出 CPU。',
   '抢占：更高优先级就绪或时间片到就切换。',
   '抢占提高响应，但增加切换与公平性设计难度。'],
 ('SJF 的现实问题', '准确预估运行时间很难，常用历史执行时间指数平均来近似。')),
 ['把周转时间当等待时间', '时间片越小越好', '忽略优先级饥饿',
  '认为 SJF 总能实现', '多级反馈队列不设 aging'],
 [('FCFS 的主要问题是什么？',
   '短作业可能排在长作业后面等待很久，产生护航效应。'),
  ('SJF 的优点与缺点是什么？',
   '平均等待时间最小；但需要预知服务时间，且长作业可能饥饿。'),
  ('RR 时间片过大或过小会怎样？',
   '过大退化为 FCFS、响应变慢；过小导致频繁切换、开销占比高。'),
  ('带权周转时间如何计算？',
   '周转时间除以服务时间，用于衡量相对等待程度。')],
 example=('RR 计算', '''
三个进程同时到达，运行时间 10、5、2（单位毫秒），一次上下文切换 0.1 ms。

**时间片 q = 2：**

```text
0-2 P1 | 2-4 P2 | 4-6 P3✓ | 6-8 P1 | 8-10 P2 | 10-12 P1 | 12-13 P2✓ | 13-17 P1✓
完成时刻：P1=17  P2=13  P3=6
平均周转 = (17+13+6)/3 = 12.0 ms
切换次数 = 8，开销 0.8 ms
P3 首次被调度 = 第 4 ms
```

**时间片 q = 5：**

```text
0-5 P1 | 5-10 P2✓ | 10-12 P3✓ | 12-17 P1✓
完成时刻：P1=17  P2=10  P3=12
平均周转 = 13.0 ms
切换次数 = 3，开销 0.3 ms
P3 首次被调度 = 第 10 ms
```

**退化成 FCFS（q 大于最长作业）：**

```text
平均周转 = (10+15+17)/3 = 14.0 ms，切换 2 次
```

三者放一起：

| | q=2 | q=5 | FCFS |
| --- | --- | --- | --- |
| 平均周转 | 12.0 ms | 13.0 ms | 14.0 ms |
| 切换开销 | 0.8 ms（4.7%） | 0.3 ms（1.8%） | 0.2 ms |
| 短作业首次响应 | **4 ms** | 10 ms | 15 ms |

**第三行才是 RR 真正买到的东西。** 平均周转那点差别其实不大，但短作业的响应时间差了近四倍——交互式系统在意的正是这一项。

代价就是切换开销：q 再小到 0.5 ms，切换次数会涨到 34 次、开销 3.4 ms，占总时间两成。**所以时间片要大于「一次切换开销的几十倍」**，这是选 q 的下界。
'''),
 advanced=('调度与公平性', '''
时间片长度是一个两头受限的参数：

<figure class="fig">
<svg viewBox="0 0 760 272" class="dg" role="img" aria-label="图 3：时间片过短与过长各自带来的问题">
<text class="th" x="380" y="28" text-anchor="middle">时间片两头都有坑，合适的区间不宽</text>
<rect class="b4" x="40" y="62" width="190" height="38" rx="8"/>
<text class="ts" x="135" y="81" text-anchor="middle" dominant-baseline="middle">太短，比如 0.5 ms</text>
<text class="ta" x="250" y="86">响应极快，但两成时间花在切换上</text>
<rect class="b2" x="40" y="108" width="190" height="38" rx="8"/>
<text class="ts" x="135" y="127" text-anchor="middle" dominant-baseline="middle">适中，10 到 100 ms</text>
<text class="ta" x="250" y="132">切换开销降到 1% 以下，响应仍可接受</text>
<rect class="b4" x="40" y="154" width="190" height="38" rx="8"/>
<text class="ts" x="135" y="173" text-anchor="middle" dominant-baseline="middle">太长，比如 1 s</text>
<text class="ta" x="250" y="178">退化成先来先服务，交互体验崩掉</text>
<text class="ta" x="380" y="214" text-anchor="middle">下界由切换开销定，上界由人能忍受的响应时间定</text>
<rect class="bg" x="40" y="228" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="245" text-anchor="middle" dominant-baseline="middle">所以通用系统大多落在几十毫秒，刚好在两条线中间</text>
</svg>
<figcaption>图 3：这个参数没有「最优值」，只有一段两边都不难受的区间</figcaption>
</figure>

现代调度器（比如 Linux 的 CFS）干脆不再用固定时间片，改成**按权重分配 CPU 时间**：每个任务记录已经用掉的虚拟运行时间，调度器总是挑虚拟时间最小的那个。时间片变成一个派生量——任务越多，每个分到的越少，但有一个最小粒度兜底。

这解决了固定时间片的一个硬伤：**任务数变化时，固定时间片要么响应变差，要么开销变大**。100 个任务、时间片 10 ms，一轮下来要 1 秒，交互任务等不起；时间片调到 1 ms，开销又上去了。按权重分配天然适应任务数的变化。

**但公平不等于好。** 完全公平意味着交互任务和后台编译平分 CPU，而用户感知上前者重要得多。所以实际调度器还要加一层：给睡眠多、运行少的任务（通常就是交互任务）一点补偿，让它们醒来时能更快被调度。这就是「公平」和「体验」之间那点必要的不公平。
''')
)

write(
 'scheduling/realtime-multicore','进阶',['实时调度','EDF','RMS','多核调度','负载均衡'],
 '实时调度的硬性时限、EDF 与 RMS，以及多核环境下的负载均衡与亲和性。',
 '实时与多处理器调度',
 ['实时调度关心「能否在截止期前完成」，比平均性能更重要。',
  'EDF 优先调度截止期最近的任务；RMS 优先调度周期最短的任务。',
  '多核调度要兼顾负载均衡、缓存亲和性与同步开销。'],
 [
  ('## 一、实时任务特征',
   '- 周期 T：任务每隔 T 到达；\n'
   '- 执行时间 C：最坏情况执行时间；\n'
   '- 截止期 D：必须完成的时刻；\n'
   '- 利用率 U = C / T。'),
  ('## 二、EDF 与 RMS',
   '**EDF（最早截止期优先）**：动态优先级，截止期越近越优先。单核上可调度条件：`Σ U_i ≤ 1`。\n\n'
   '**RMS（速率单调）**：静态优先级，周期越短优先级越高。可调度充分条件：`Σ U_i ≤ n(2^(1/n)-1)`。\n\n'
   + FIG_EDF_RMS + '\n\n'
   '两者的根本差别是**优先级按什么定**：RMS 按周期（任务一确定就固定不变），'
   'EDF 按当前截止期（每次调度都重新算）。\n\n'
   'RMS 的可调度上限 `n(2^(1/n)-1)` 在 n 很大时趋近 **ln2 ≈ 0.69**，也就是 CPU 利用率超过约 69% 就'
   '不保证能调度；EDF 理论上能到 100%。\n\n'
   '> [!NOTE] 利用率高不等于更该选 EDF\n'
   '> RMS 的价值在**可预测**：优先级固定，行为好分析，过载时也是低优先级任务先失效。'
   'EDF 过载时的表现则比较糟——截止期临近的任务互相抢占，可能导致大批任务同时错过。'
   '所以安全关键系统常用 RMS。'),
  ('## 三、多核调度',
   '- **负载平衡**：把任务分到空闲核；\n'
   '- **缓存亲和**：尽量让任务留在原核，减少 Cache 失效；\n'
   '- **NUMA 感知**：优先访问本地内存。\n\n'
   '平衡与亲和相互矛盾，需要折中。'),
  ('## 四、优先级反转',
   '低优先级任务持有高优先级任务需要的锁，中优先级任务抢占低任务，导致高任务被间接阻塞。\n\n'
   '解决：优先级继承或优先级天花板协议。'),
 ],
 fig([(25,66,125,44,'实时任务','周期/截止期','b1'),(175,66,125,44,'EDF/RMS','选择任务','b2'),
      (325,66,125,44,'多核','负载/亲和','b3'),(475,66,125,44,'同步','优先级继承','b5'),
      (625,66,110,44,'结果','满足时限','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：实时与多核调度的关注点',
     head='实时看截止期，多核看平衡与亲和',
     foot='EDF 动态 · RMS 静态 · 优先级继承防反转'),
 ('硬实时与软实时',
  ['硬实时错过截止期会导致严重后果（如刹车控制）。',
   '软实时偶尔超时只降低体验（如视频播放）。',
   '硬实时要做最坏情况分析，不能只看平均。'],
 ('多核不是线性加速', '同步、缓存一致性与内存带宽会限制扩展。')),
 ['用平均执行时间做实时分析', 'EDF 与 RMS 混淆', '多核只追求负载均衡',
  '忽略优先级反转', '认为 CPU 核数加倍性能加倍'],
 [('实时任务的主要参数有哪些？',
   '周期 T、最坏执行时间 C、截止期 D 与利用率 U=C/T。'),
  ('EDF 与 RMS 的区别是什么？',
   'EDF 按截止期动态选择，利用率上限高；RMS 按周期静态定优先级，实现简单。'),
  ('什么是优先级反转？',
   '高优先级任务等待低优先级任务持有的锁，被中优先级任务间接阻塞。'),
  ('多核调度的两个主要矛盾是什么？',
   '负载均衡与缓存亲和/NUMA 本地性之间的权衡。')],
 example=('利用率判断', '''
RMS（单调速率调度）有一个只需要加减乘除的充分条件：

```text
U = Σ (Ci / Ti) ≤ n × (2^(1/n) - 1)
```

右边那个上界随任务数下降：

| 任务数 n | 上界 |
| --- | --- |
| 1 | 100% |
| 2 | 82.8% |
| 3 | 78.0% |
| 4 | 75.7% |
| 10 | 71.8% |
| 趋于无穷 | **69.3%**（ln 2） |

**例一，三个任务：**

```text
(C,T) = (1,4)、(2,6)、(1,8)
U = 0.25 + 0.333 + 0.125 = 0.708
0.708 ≤ 0.780  →  一定可调度
```

**例二，同样三个任务但更紧：**

```text
(C,T) = (2,5)、(2,6)、(2,8)
U = 0.40 + 0.333 + 0.25 = 0.983
0.983 > 0.780  →  判不出来
```

第二例的关键在于：**这个条件是充分不必要的**。超过上界不等于不可调度，只是这个简单公式判不了，要换成响应时间分析逐个任务算最坏完成时间。

**所以实际工程里这个上界的用法是「快速筛选」**：算出来小于上界，直接放心；大于上界，再上更贵的分析工具。而不是看到 0.983 就下结论说不行——那会白白浪费将近三成的 CPU。
'''),
 advanced=('可调度性分析', '''
那个上界为什么会随任务数下降，而且停在 69.3%：

<figure class="fig">
<svg viewBox="0 0 760 272" class="dg" role="img" aria-label="图 3：RMS 可调度性利用率上界随任务数增加而下降">
<text class="th" x="380" y="28" text-anchor="middle">任务越多，这条保守线压得越低</text>
<text class="ts" x="24" y="76" dominant-baseline="middle">1 个任务</text>
<rect class="b2" x="150" y="62" width="500" height="26" rx="5"/>
<text class="ts" x="400" y="76" text-anchor="middle" dominant-baseline="middle">100%</text>
<text class="ts" x="24" y="110" dominant-baseline="middle">2 个任务</text>
<rect class="b2" x="150" y="96" width="414" height="26" rx="5"/>
<text class="ts" x="357" y="110" text-anchor="middle" dominant-baseline="middle">82.8%</text>
<text class="ts" x="24" y="144" dominant-baseline="middle">3 个任务</text>
<rect class="b3" x="150" y="130" width="390" height="26" rx="5"/>
<text class="ts" x="345" y="144" text-anchor="middle" dominant-baseline="middle">78.0%</text>
<text class="ts" x="24" y="178" dominant-baseline="middle">10 个任务</text>
<rect class="b3" x="150" y="164" width="359" height="26" rx="5"/>
<text class="ts" x="330" y="178" text-anchor="middle" dominant-baseline="middle">71.8%</text>
<text class="ts" x="24" y="212" dominant-baseline="middle">任务数趋于无穷</text>
<rect class="b4" x="150" y="198" width="347" height="26" rx="5"/>
<text class="ts" x="324" y="212" text-anchor="middle" dominant-baseline="middle">69.3%</text>
<rect class="bg" x="40" y="238" width="680" height="28" rx="9"/>
<text class="ts" x="380" y="252" text-anchor="middle" dominant-baseline="middle">这是充分条件：低于它一定行，高于它要另算，不是一定不行</text>
</svg>
<figcaption>图 3：这条线保守，是因为它要对所有可能的周期组合都成立</figcaption>
</figure>

**为什么会有三成「浪费」？** 因为这个界必须对**最坏的周期组合**成立。当两个任务的周期互为质数、相位又最不利时，低优先级任务要等的空档最多。任务数越多，出现这种不利组合的可能性越大，所以界越保守。

反过来，如果周期之间是**整数倍关系**（比如 10 ms、20 ms、40 ms），实际可以做到接近 100% 的利用率——因为高优先级任务的释放时刻总能和低优先级对齐，不会出现碎片化的空档。

**这给出一条很实际的设计建议：把实时任务的周期设计成整数倍。** 同样的任务集，周期取 10/20/40 比取 10/17/33 能多跑两三成的负载，而这件事在系统设计阶段就能定下来，比后期调优便宜得多。

另外两条：

- **EDF（最早截止期优先）的上界是 100%**，不随任务数下降。代价是运行时开销更大（每次都要比较绝对截止期），而且超载时的行为更难预测——RMS 超载时是低优先级任务先崩，EDF 超载时可能所有任务一起崩。
- **上面算的都是单核。** 多核的可调度性分析要复杂得多，简单的利用率界在多核上不成立。
''')
)

write(
 'scheduling/metrics','进阶',['调度指标','等待时间','周转时间','响应比','甘特图'],
 '调度性能指标的定义与计算方法，通过甘特图系统化求解等待时间、周转时间与带权周转时间。',
 '调度指标与计算',
 ['调度计算题的关键是先画甘特图，再按定义逐项统计。',
  '到达时间与服务时间不同，周转与等待不能混用。',
  '响应比 HRRN 兼顾等待时间与短作业，但每次调度都要重算。'],
 [
  ('## 一、四个指标',
   '```text\n完成时刻 F_i\n周转时间 T_i = F_i - 到达时间 A_i\n等待时间 W_i = T_i - 服务时间 S_i\n带权周转 = T_i / S_i\n响应比 R = (等待时间 + 服务时间) / 服务时间\n```\n\n'
   + FIG_GANTT + '\n\n'
   '把指标画到甘特图上，关系就很清楚了：**周转时间从"到达"算起**（不是从开始运行算起），'
   '它减去真正占用 CPU 的服务时间，剩下的才是等待时间。\n\n'
   '最常见的错法就是把服务时间当成周转时间，或者忘了进程是在不同时刻到达的。'),
  ('## 二、计算步骤',
   '1. 按算法画出每个时间段的运行进程（甘特图）；\n'
   '2. 从图中读出每个进程完成时刻；\n'
   '3. 代入公式算周转与等待；\n'
   '4. 求平均并按需算带权值。'),
  ('## 三、常见错误',
   '- 把服务时间当周转时间；\n'
   '- 抢占调度未考虑新到达进程；\n'
   '- RR 时间片边界算错；\n'
   '- 忽略进程到达时间不一致。'),
  ('## 四、HRRN',
   '高响应比优先在每次调度时计算 R，选最大者。\n\n'
   '短作业因 S 小而 R 高，长作业随等待增加 R 上升，兼顾两者。\n\n'
   '> [!TIP] 非抢占\n> HRRN 通常是非抢占式，不必在每个时间片重新计算。'),
 ],
 fig([(25,66,125,44,'到达时间','A_i','b1'),(175,66,125,44,'甘特图','确定完成时刻','b2'),
      (325,66,125,44,'周转时间','F_i - A_i','b3'),(475,66,125,44,'等待时间','T_i - S_i','b5'),
      (625,66,110,44,'平均值','汇总','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：调度计算的标准流程',
     head='先画甘特图，再套公式',foot='周转=完成-到达 · 等待=周转-服务'),
 ('带权周转的意义',
  ['同样等待 10 ms，对 1 ms 作业和 100 ms 作业影响不同。',
   '带权周转衡量相对等待程度，越接近 1 越好。'],
 ('别忘抢占点', '抢占式算法在新进程到达时必须检查是否抢占当前进程。')),
 ['把服务时间当周转时间', '忽略到达时间', 'RR 时间片边界错误',
  'HRRN 每次都重算却当抢占式', '平均带权写成带权平均倒数'],
 [('周转时间如何计算？',
   '完成时刻减去到达时间。'),
  ('等待时间与周转时间的关系是什么？',
   '等待时间 = 周转时间 - 服务时间。'),
  ('响应比公式是什么？',
   '(等待时间 + 服务时间) / 服务时间。'),
  ('为什么调度计算要先画甘特图？',
   '甘特图直观给出每个进程的运行区间与完成时刻，后续计算有据可依。')],
 example=('SJF 非抢占计算', '''
四个进程，到达时间与运行时间：

```text
P1 到达 0，运行 7
P2 到达 2，运行 4
P3 到达 4，运行 1
P4 到达 5，运行 4
```

**先来先服务：**

```text
P1: 0-7   P2: 7-11   P3: 11-12   P4: 12-16
周转时间 = 完成 - 到达
  P1=7  P2=9  P3=8  P4=11   平均 8.75
等待时间 = 周转 - 运行
  P1=0  P2=5  P3=7  P4=7    平均 4.75
```

**短作业优先（非抢占）：**

```text
0 时刻只有 P1，先跑 P1: 0-7
7 时刻就绪队列有 P2(4)、P3(1)、P4(4) → 选最短的 P3: 7-8
8 时刻 P2 和 P4 都是 4，先到的 P2: 8-12
最后 P4: 12-16

周转  P1=7  P2=10  P3=4  P4=11   平均 8.00
等待  P1=0  P2=6   P3=3  P4=7    平均 4.00
```

| | FCFS | SJF |
| --- | --- | --- |
| 平均周转 | 8.75 | 8.00 |
| 平均等待 | 4.75 | **4.00** |
| 最长等待 | 7（P3） | 7（P4） |

**平均等待降了 16%，但最长等待没变。** 这是 SJF 的典型特征：它优化的是平均值，对最坏情况没有帮助——甚至更糟，因为长作业可能被源源不断的短作业无限推迟（饥饿）。

注意这里 P1 独占了前 7 个时刻，SJF 完全没机会发挥。**如果改成抢占式（最短剩余时间优先）**，P3 在第 4 时刻到达时会立刻抢占 P1，平均等待还能再降——代价是多几次上下文切换，而且长作业的饥饿问题更严重。
'''),
 advanced=('从题目到系统', '''
教科书算的指标和真实系统关心的指标，重合度没有想象中高：

<figure class="fig">
<svg viewBox="0 0 760 282" class="dg" role="img" aria-label="图 3：教科书调度指标与真实系统关心的指标对比">
<text class="th" x="380" y="28" text-anchor="middle">题目算平均值，系统盯分位数</text>
<rect class="bg" x="30" y="52" width="330" height="150" rx="10"/>
<text class="th" x="195" y="74" text-anchor="middle">题目里的指标</text>
<text class="ts" x="195" y="104" text-anchor="middle">平均周转时间</text>
<text class="ts" x="195" y="128" text-anchor="middle">平均等待时间</text>
<text class="ts" x="195" y="152" text-anchor="middle">假设：任务数固定、运行时间已知</text>
<text class="ta" x="195" y="180" text-anchor="middle">能手算，便于比较算法</text>
<rect class="bg" x="400" y="52" width="330" height="150" rx="10"/>
<text class="th" x="565" y="74" text-anchor="middle">系统里的指标</text>
<text class="ts" x="565" y="104" text-anchor="middle">响应时间的 P99</text>
<text class="ts" x="565" y="128" text-anchor="middle">有没有任务被饿死</text>
<text class="ts" x="565" y="152" text-anchor="middle">现实：任务随时来，运行时间未知</text>
<text class="ta" x="565" y="180" text-anchor="middle">只能实测，无法手算</text>
<text class="ta" x="380" y="226" text-anchor="middle">最大的差别：真实系统事先不知道一个任务要跑多久</text>
<rect class="bg" x="40" y="240" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="257" text-anchor="middle" dominant-baseline="middle">所以 SJF 在现实中不可直接实现，只能靠历史行为去预测</text>
</svg>
<figcaption>图 3：右边那一列没有一个能在考卷上算出来</figcaption>
</figure>

「运行时间未知」这一条，决定了真实调度器的形态。SJF 要知道每个任务要跑多久，而这在通用系统里拿不到。于是有了**多级反馈队列**这个近似：

```text
新任务进最高优先级队列，时间片很短
用完整个时间片还没结束 → 降一级，时间片加倍
主动让出 CPU（等 IO）   → 留在原级或升一级
```

它的逻辑是：**短任务会在高优先级队列里跑完，长任务自己沉下去**——不需要预先知道运行时间，而行为近似 SJF。交互式任务频繁等 IO，所以一直待在高优先级，响应快；CPU 密集的后台任务沉到底层，拿大时间片，切换开销小。

这个设计里还藏着一个防饥饿的机制：**定期把所有任务提回最高优先级**（老化）。不然长时间在底层的任务可能永远等不到 CPU——这正好补上了 SJF 最大的缺陷。
''')
)

write(
 'sync/critical-section','进阶',['临界区','互斥','同步','原子操作','Peterson'],
 '临界区问题、互斥的四项要求与软硬件解决办法，理解为什么单纯加锁还不够。',
 '临界区与互斥',
 ['临界区是访问共享资源的代码段，必须保证同一时刻只有一个进程进入。',
  '互斥方案要满足：互斥、前进、有限等待，以及（弱/强）原子性假设。',
  '软件算法（Peterson）与硬件原语（TSL、Swap）是两种实现路径。'],
 [
  ('## 一、四项要求',
   '1. **互斥**：同一时刻最多一个进程在临界区；\n'
   '2. **前进**：临界区空时必须能选出一个进入者；\n'
   '3. **有限等待**：请求者不会无限等待；\n'
   '4. **无关性**：临界区外进程不影响其他进程。\n\n'
   + FIG_CRITICAL_SECTION + '\n\n'
   '把代码分成四段之后，四项要求各自落在哪一段就清楚了：**互斥**由进入区和退出区配合保证，'
   '**前进**要求临界区空时进入区不能把所有人都挡住，**有限等待**要求进入区不能让某个进程被无限插队，'
   '**无关性**则是说剩余区的进程不该影响别人。\n\n'
   '排查同步 bug 时也按这个分段看：死锁多半是退出区漏了释放，饥饿多半是进入区的选择策略有偏。'),
  ('## 二、软件方案 Peterson',
   '用两个数组 `flag[]` 与变量 `turn` 表达「我想进」和「轮到谁」。\n\n'
   '```c\nflag[i] = true; turn = j;\nwhile (flag[j] && turn == j);\n// critical section\nflag[i] = false;\n```\n\n'
   '满足互斥、前进与有限等待，但只适合两个进程。'),
  ('## 三、硬件支持',
   '**关中断**：简单但只适合单核，且滥用会影响中断响应。\n\n'
   '**TSL/Test-and-Set**：原子地读取并置位，配合忙等实现锁。\n\n'
   '**Swap**：原子交换两个变量。\n\n'
   '> [!CAUTION] 忙等浪费 CPU\n> 硬件原语实现自旋锁适合短临界区；长临界区应阻塞等待。'),
  ('## 四、应用层建议',
   '优先使用语言/库提供的互斥量，而不是自己实现算法；理解底层机制是为了正确选择锁与避免死锁。'),
 ],
 fig([(25,66,125,44,'进入区','申请许可','b1'),(175,66,125,44,'临界区','访问共享资源','b2'),
      (325,66,125,44,'退出区','释放许可','b3'),(475,66,125,44,'剩余区','其他计算','b5'),
      (625,66,110,44,'互斥','同一时刻1个','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：临界区的四段结构',
     head='互斥是正确性要求，前进与有限等待是活性要求',
     foot='软件算法依赖原子读写 · 硬件原语更高效'),
 ('忙等与阻塞',
  ['自旋锁在等待时不让出 CPU，适合极短临界区。',
   '互斥量在等待时阻塞进程，适合长临界区。',
   '单核上自旋等待毫无意义，因为持有者无法运行。'],
 ('原子性假设', 'Peterson 算法依赖读写操作的原子性；编译器与 CPU 重排可能破坏假设。')),
 ['单核上用自旋锁等长临界区', '忘在退出区释放锁', '用普通布尔变量实现互斥',
  '临界区内做长 I/O', '忽略编译器/CPU 重排'],
 [('临界区问题的四项要求是什么？',
   '互斥、前进、有限等待与进程无关性。'),
  ('Peterson 算法依赖什么？',
   'flag 数组与 turn 变量，以及读写操作的原子性；适合两个进程。'),
  ('自旋锁与互斥量的区别是什么？',
   '自旋锁忙等、不阻塞，适合短临界区；互斥量阻塞等待，适合长临界区。'),
  ('为什么单核上自旋等待不合适？',
   '持有锁的进程无法在等待期间运行，只会白白浪费 CPU 时间片。')],
 example=('错误示例', '''
一段看起来没问题、实际会出错的代码：

```c
// 线程 A                  // 线程 B
data = 42;                 while (!ready) { }
ready = true;              print(data);     // 可能打印 0
```

直觉上 B 看到 `ready` 为真时，`data` 一定已经是 42 了。实际不一定，有三层原因：

```text
编译器重排  优化器看到两个变量无依赖，可能把 ready = true 提前
CPU 乱序    即使指令顺序对，store buffer 也可能让 ready 先对外可见
缓存不一致  两个核看到的写入顺序可能不同
```

**三层都要堵住，只堵一层没用。** 常见的错误修法：

```c
volatile bool ready;        // 只禁止编译器优化，挡不住 CPU 乱序
```

`volatile` 在 C/C++ 里只保证「每次都真的去读内存」，**不提供任何内存序保证**。它能解决「循环被优化成死循环」，解决不了上面这个问题。

正确做法是用带内存序的原子操作：

```c
// 线程 A
data = 42;
atomic_store_explicit(&ready, true, memory_order_release);

// 线程 B
while (!atomic_load_explicit(&ready, memory_order_acquire)) { }
print(data);   // 保证看到 42
```

`release` 保证它之前的写都先完成，`acquire` 保证它之后的读都后发生。**这一对配合起来，才建立起跨线程的「发生在之前」关系。**
'''),
 advanced=('内存屏障', '''
上面那段代码出错的根源，画出来是这样：

<figure class="fig">
<svg viewBox="0 0 760 276" class="dg" role="img" aria-label="图 3：写操作被重排后另一个线程观察到的顺序">
<text class="th" x="380" y="28" text-anchor="middle">程序里的顺序，不等于别人看到的顺序</text>
<text class="ts" x="24" y="80" dominant-baseline="middle">线程 A 写的</text>
<rect class="b2" x="110" y="62" width="200" height="36" rx="7"/>
<text class="ts" x="210" y="80" text-anchor="middle" dominant-baseline="middle">① data = 42</text>
<line class="l" x1="310" y1="80" x2="328" y2="80" marker-end="url(#arr)"/>
<rect class="b2" x="330" y="62" width="200" height="36" rx="7"/>
<text class="ts" x="430" y="80" text-anchor="middle" dominant-baseline="middle">② ready = true</text>
<text class="ts" x="24" y="140" dominant-baseline="middle">线程 B 看到的</text>
<rect class="b4" x="110" y="122" width="200" height="36" rx="7"/>
<text class="ts" x="210" y="140" text-anchor="middle" dominant-baseline="middle">② ready = true</text>
<line class="l" x1="310" y1="140" x2="328" y2="140" marker-end="url(#arr)"/>
<rect class="b4" x="330" y="122" width="200" height="36" rx="7"/>
<text class="ts" x="430" y="140" text-anchor="middle" dominant-baseline="middle">① data = 42</text>
<text class="ta" x="620" y="140" text-anchor="middle">顺序反了</text>
<text class="ta" x="380" y="186" text-anchor="middle">于是 B 在两者之间醒来，读到的 data 还是旧值</text>
<rect class="bg" x="40" y="200" width="680" height="64" rx="9"/>
<text class="ts" x="380" y="218" text-anchor="middle" dominant-baseline="middle">三层都会重排：编译器优化、CPU 乱序执行、写缓冲延迟可见</text>
<text class="ts" x="380" y="238" text-anchor="middle" dominant-baseline="middle">volatile 只挡住第一层，另外两层要靠内存屏障</text>
<text class="ts" x="380" y="258" text-anchor="middle" dominant-baseline="middle">release 与 acquire 成对出现，才建立起跨线程的先后关系</text>
</svg>
<figcaption>图 3：单线程里看不出任何问题，因为重排保证了单线程语义不变</figcaption>
</figure>

**重排的前提是「单线程语义不变」**，所以这类 bug 在单线程测试里百分之百测不出来，在弱并发下也很少触发——它往往要在生产的高并发环境里跑几天才出现一次，而且无法复现。

几种屏障强度，由弱到强：

| 屏障 | 保证 | 开销 |
| --- | --- | --- |
| `relaxed` | 只保证原子性，不保证顺序 | 几乎为零 |
| `acquire` / `release` | 建立成对的先后关系 | 小，x86 上几乎免费 |
| `seq_cst` | 全局唯一的总顺序 | 最大，通常要一条完整屏障指令 |

**x86 的内存模型比较强**（store-store 和 load-load 都不会重排），所以很多在 x86 上「测着没问题」的代码，搬到 ARM 上就出错——ARM 的内存模型弱得多。这是跨架构移植时最容易踩的一类坑，而且症状完全随机。

实践上的建议很简单：**不要自己推理内存序，用现成的同步原语**。互斥锁、条件变量、并发队列内部已经把屏障放对了。只有在写无锁数据结构时才需要直接碰这些，而那件事的难度比看起来高一个量级。
''')
)

write(
 'sync/semaphore-monitor','进阶',['信号量','PV 操作','管程','条件变量'],
 '信号量与管程的机制与用法，理解二元信号量、计数信号量与条件变量各自的适用场景。',
 '信号量与管程',
 ['信号量是整型计数器，P 申请、V 释放，原子执行。',
  '管程把共享数据与操作封装起来，同一时刻只允许一个进程进入，并用条件变量等待。',
  '信号量灵活但易写错；管程更结构化，是现代语言主流。'],
 [
  ('## 一、信号量',
   '```c\nP(S) { while (S <= 0); S--; }   // 申请\nV(S) { S++; }                  // 释放\n```\n\n'
   '- **二元信号量** S∈{0,1}：等价互斥锁；\n'
   '- **计数信号量**：控制多个同类资源；\n'
   '- P/V 必须原子，通常由内核实现。\n\n'
   '> [!WARNING] P 的顺序很关键\n> 多个 P 顺序颠倒可能造成死锁；V 的顺序通常影响较小。'),
  ('## 二、管程',
   '管程由局部变量、操作过程与初始化代码组成，编译器/运行时保证互斥进入。\n\n'
   '条件变量提供等待/通知：\n\n'
   '```text\nwait(c)：释放管程并阻塞\n signal(c)：唤醒一个等待者\n```'),
  ('## 三、对比',
   '| 维度 | 信号量 | 管程 |\n| --- | --- | --- |\n'
   '| 封装性 | 弱，全局可见 | 强，数据与操作封装 |\n'
   '| 正确性 | 依赖程序员 | 语言/运行时保证互斥 |\n'
   '| 灵活性 | 高 | 中 |\n'
   '| 适用 | 内核、简单同步 | 高级语言并发编程 |\n\n'
   + FIG_SEM_MONITOR + '\n\n'
   '核心差别是**谁来保证互斥**：信号量把 P/V 交给程序员，写漏一个 `V` 就永久死锁；'
   '管程把互斥做进语言，进入管程自动加锁、离开自动释放，程序员只需要关心条件变量。\n\n'
   'Java 的 `synchronized` 就是管程思路的直接体现——你不用写"释放"，出了代码块自动放。'),
  ('## 四、常见模式',
   '- 互斥：`P(mutex)...V(mutex)`；\n'
   '- 同步：用初值 0 的信号量等待事件；\n'
   '- 资源计数：初值为资源数。'),
 ],
 fig([(25,66,125,44,'共享数据','受保护资源','b1'),(175,66,125,44,'P 操作','申请/阻塞','b2'),
      (325,66,125,44,'临界区','访问资源','b3'),(475,66,125,44,'V 操作','释放/唤醒','b5'),
      (625,66,110,44,'下一个','进入临界区','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：信号量保护的临界区流程',
     head='信号量是计数器，管程是结构化封装',foot='P 申请 · V 释放 · 管程自带互斥'),
 ('wait 必须在循环中',
  ['虚假唤醒与多次通知会让单次 if 判断失效。',
   '正确写法：`while (!condition) wait(c);`。',
   '信号量没有条件变量这种语义，但也要注意顺序。'],
 ('信号量初值怎么定', '互斥设 1，同步等待设 0，资源池设资源数量。')),
 ['P/V 不成对', '多个 P 顺序随意', '在管程外用 if 判断条件',
  '把信号量当普通变量读写', '忘记唤醒等待者'],
 [('P/V 操作的语义是什么？',
   'P 申请资源，S 减一，若 S≤0 则阻塞；V 释放资源，S 加一并可能唤醒等待者。'),
  ('二元信号量与互斥量的关系是什么？',
   '初值为 1 的二元信号量可以实现互斥，效果类似互斥锁。'),
  ('管程相比信号量的优势是什么？',
   '把共享数据与操作封装，互斥由语言或运行时保证，减少人为错误。'),
  ('为什么条件变量 wait 要放在 while 中？',
   '防止虚假唤醒或条件被其他线程改变，必须在循环中重新检查条件。')],
 example=('生产者消费者骨架', '''
三个信号量，顺序错一个就死锁：

```c
semaphore mutex = 1;    // 互斥访问缓冲区
semaphore empty = N;    // 空槽数
semaphore full  = 0;    // 满槽数

// 生产者                       // 消费者
P(empty);                      P(full);
P(mutex);                      P(mutex);
  put(item);                     item = get();
V(mutex);                      V(mutex);
V(full);                       V(empty);
```

**把生产者的前两行调换会怎样：**

```c
P(mutex);      // 先拿锁
P(empty);      // 再等空槽
```

缓冲区满时，生产者**拿着 mutex 阻塞在 P(empty) 上**。消费者想取走一个腾出空位，但它第二步要 P(mutex)——而 mutex 在生产者手里。两边互相等，死锁。

整个过程大约是这样：

```text
缓冲区满（empty = 0，full = N）
生产者  P(mutex) 成功 → P(empty) 阻塞，mutex 没还
消费者  P(full)  成功 → P(mutex) 阻塞
两个都在等对方手里的东西，谁也醒不过来
```

**规律可以总结成一句：资源信号量要在互斥信号量外面。** 换句话说，`P(mutex)` 必须是最后一个 P，`V(mutex)` 必须是第一个 V。

这条规律的道理在于：**持有锁的时候绝不能阻塞在另一个可能长期不可用的东西上**。它不只适用于信号量——数据库事务里「持有行锁时去调外部接口」、业务代码里「持有锁时去申请连接池」，都是同一个错误的不同外衣。
'''),
 advanced=('信号量与条件变量不是一回事', '''
两者长得像，但有一个决定性差别：

<figure class="fig">
<svg viewBox="0 0 760 282" class="dg" role="img" aria-label="图 3：信号量有计数状态而条件变量没有">
<text class="th" x="380" y="28" text-anchor="middle">一个有记忆，一个没有</text>
<rect class="bg" x="30" y="52" width="330" height="150" rx="10"/>
<text class="th" x="195" y="74" text-anchor="middle">信号量</text>
<text class="ts" x="195" y="104" text-anchor="middle">内部有一个计数器</text>
<text class="ts" x="195" y="128" text-anchor="middle">先 V 后 P，计数留着，P 不会阻塞</text>
<text class="ts" x="195" y="152" text-anchor="middle">信号不会丢</text>
<text class="ta" x="195" y="180" text-anchor="middle">适合「数资源个数」</text>
<rect class="bg" x="400" y="52" width="330" height="150" rx="10"/>
<text class="th" x="565" y="74" text-anchor="middle">条件变量</text>
<text class="ts" x="565" y="104" text-anchor="middle">没有任何内部状态</text>
<text class="ts" x="565" y="128" text-anchor="middle">signal 时没人在等，这次信号就没了</text>
<text class="ts" x="565" y="152" text-anchor="middle">必须配一个外部谓词</text>
<text class="ta" x="565" y="180" text-anchor="middle">适合「等某个条件成立」</text>
<text class="ta" x="380" y="226" text-anchor="middle">所以条件变量永远要写成 while 循环，不能用 if</text>
<rect class="bg" x="40" y="240" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="257" text-anchor="middle" dominant-baseline="middle">因为被唤醒不等于条件成立，可能是虚假唤醒或被别人抢先</text>
</svg>
<figcaption>图 3：丢信号这件事，是两者最大也最容易踩的差别</figcaption>
</figure>

「条件变量没有记忆」这一条，决定了它的标准用法：

```c
pthread_mutex_lock(&m);
while (!condition) {              // 一定是 while，不是 if
    pthread_cond_wait(&cv, &m);
}
// 这里 condition 一定成立，而且还持有锁
pthread_mutex_unlock(&m);
```

三个为什么：

- **为什么要 `while`。** 被唤醒不代表条件成立——可能是虚假唤醒（允许发生），也可能是被唤醒后、拿到锁之前又被别的线程抢走了资源。醒来必须重新检查。
- **为什么 `wait` 要传锁进去。** 它要原子地「释放锁 + 进入等待」。如果分两步做，中间的窗口里 signal 可能发生，而这个信号就丢了。
- **为什么谓词要用锁保护。** 检查条件和进入等待必须在同一个临界区里，否则同样有丢信号的窗口。

**信号量不需要这些，因为它自己就是那个状态。** 代价是表达能力弱一些：它只能数个数，表达不了「队列非空且缓冲区未满且没有其他写者」这类复合条件——那种场景就只能用条件变量（或者多个信号量拼，而拼多了就容易出现上一节那种顺序死锁）。
''')
)

write(
 'sync/classic-problems','进阶',['经典同步问题','生产者消费者','读者写者','哲学家进餐'],
 '三类经典同步问题的约束、PV 写法与常见错误，掌握从问题约束推导信号量的思路。',
 '经典同步问题',
 ['生产者—消费者：缓冲区满不能生产，空不能消费；需要互斥与两个同步信号量。',
  '读者—写者：多读可并发，写必须互斥；要注意写者饥饿。',
  '哲学家进餐：既要互斥拿叉子，又要避免死锁与饥饿。'],
 [
  ('## 一、生产者—消费者',
   '三个信号量：`empty=N`、`full=0`、`mutex=1`。\n\n'
   '生产者：`P(empty) → P(mutex) → 放入 → V(mutex) → V(full)`\n\n'
   '消费者：`P(full) → P(mutex) → 取出 → V(mutex) → V(empty)`\n\n'
   + FIG_PRODUCER_CONSUMER + '\n\n'
   '三个信号量分工明确：`mutex` 管**互斥**（同一时刻只有一个进程动缓冲区），'
   '`empty` 和 `full` 管**同步**（有没有空位可放、有没有产品可取）。\n\n'
   '> [!CAUTION] 顺序不能反\n'
   '> 先 `P(mutex)` 再 `P(empty)`，会在缓冲满时死锁：生产者**拿着锁**去等空位，'
   '而空位要消费者取走产品才会有，消费者却拿不到锁。两边互相等，谁都动不了。\n'
   '> 记一条通用规则：**互斥信号量永远放在最内层**，先同步后互斥。'
   '所有经典同步问题都适用，不只是生产者—消费者。'),
  ('## 二、读者—写者',
   '- 读读允许，读写/写写互斥；\n'
   '- `rwmutex` 保护写者互斥，`mutex` 保护 readcount；\n'
   '- 第一个读者 P(rwmutex)，最后一个读者 V(rwmutex)。\n\n'
   '写者饥饿可通过「写优先」队列改善。'),
  ('## 三、哲学家进餐',
   '五支叉子五个信号量初值 1。若每人先拿左再拿右，可能同时拿到左叉形成死锁。\n\n'
   '解决：\n\n'
   '- 最多允许 4 人同时进餐；\n'
   '- 按编号顺序拿叉子；\n'
   '- 只有左右都可用才拿起（原子操作）。'),
  ('## 四、解题套路',
   '1. 找出共享资源与互斥点；\n'
   '2. 找出等待条件，设同步信号量；\n'
   '3. 写 P/V 顺序并检查死锁；\n'
   '4. 用极端情况验证（缓冲满、全是读者）。'),
 ],
 fig([(25,66,125,44,'生产者','P(empty)/P(mutex)','b1'),(175,66,125,44,'缓冲区','N 个槽位','b2'),
      (325,66,125,44,'消费者','P(full)/P(mutex)','b3'),(475,66,125,44,'同步','empty/full','b5'),
      (625,66,110,44,'互斥','mutex','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：生产者消费者中的三类信号量',
     head='先区分互斥与同步，再写 PV',
     foot='P 顺序错会死锁 · V 顺序通常较自由'),
 ('写者优先的代价',
  ['写优先能减少写者饥饿，但可能降低读者并发度。',
   '公平性设计要明确写在题目假设里。',
   '读者—写者问题没有唯一正确写法，关键是满足约束。'],
 ('验证很重要', '用「缓冲满/空」「第一个读者/最后一个读者」等边界场景检查代码。')),
 ['生产者先 P(mutex) 再 P(empty)', '读 count 不加锁', '哲学家都先拿左叉',
  '忘记 V 操作', '把同步信号量当初值 1'],
 [('生产者消费者需要哪些信号量？',
   'empty（空槽数，初值 N）、full（满槽数，初值 0）与 mutex（互斥，初值 1）。'),
  ('为什么生产者不能先 P(mutex)？',
   '缓冲区满时生产者持锁等待 empty，消费者无法进入取数释放 empty，形成死锁。'),
  ('读者—写者问题的主要约束是什么？',
   '多个读者可同时读；写者必须互斥；读者与写者不能同时访问。'),
  ('哲学家进餐如何避免死锁？',
   '限制同时进餐人数、按编号顺序拿叉子，或用原子操作保证左右叉同时可用。')],
 example=('写者优先思路', '''
读者写者问题的三种变体，差别全在「谁可以插队」：

**读者优先**（最朴素的写法）：

```c
P(rmutex);
  if (++readcount == 1) P(wmutex);   // 第一个读者锁住写者
V(rmutex);
  ... 读 ...
P(rmutex);
  if (--readcount == 0) V(wmutex);   // 最后一个读者放行
V(rmutex);
```

问题：**只要读者源源不断，`readcount` 永远不为 0，写者饿死。** 一个读多写少的系统里，写操作可能几分钟都排不上。

**写者优先**：加一个「有写者在等」的标志，新来的读者看到它就先排队，不再抢在等待中的写者前面。

```text
效果：写者最多等当前这批正在读的读者结束
代价：读者的平均等待时间上升
```

**公平（读写都不饿死）**：加一个 FIFO 队列，按到达顺序放行，只是连续的读者可以合并成一批并发进入。

三者对照：

| 变体 | 读者等待 | 写者等待 | 谁会饿死 |
| --- | --- | --- | --- |
| 读者优先 | 最短 | **可能无限** | 写者 |
| 写者优先 | 变长 | 有上限 | 可能是读者 |
| 公平 | 中等 | 有上限 | 都不会 |

**实际系统几乎都选第三种。** 因为前两种的「饿死」不是理论问题——读多写少的缓存系统里，读者优先的写者真的会被饿到超时；而写频繁的场景下，写者优先又会让读延迟不可控。

Java 的 `ReentrantReadWriteLock` 默认是非公平的（吞吐高），但提供公平模式；数据库的行锁几乎都是公平排队的——**越是不能容忍长尾的场景，越要选公平**。
'''),
 advanced=('从 PV 到高级同步', '''
同步原语有一条很清楚的抽象阶梯，越往上越难用错：

<figure class="fig">
<svg viewBox="0 0 760 266" class="dg" role="img" aria-label="图 3：同步原语从信号量到并发容器的抽象层级">
<text class="th" x="380" y="28" text-anchor="middle">越往上越难用错，也越不灵活</text>
<rect class="b1" x="120" y="56" width="520" height="40" rx="9"/>
<text class="ts" x="380" y="76" text-anchor="middle" dominant-baseline="middle">并发容器与通道：队列、映射、CSP 风格的通信</text>
<rect class="b2" x="120" y="102" width="520" height="40" rx="9"/>
<text class="ts" x="380" y="122" text-anchor="middle" dominant-baseline="middle">管程：锁与条件变量绑在一起，进入即持锁</text>
<rect class="b3" x="120" y="148" width="520" height="40" rx="9"/>
<text class="ts" x="380" y="168" text-anchor="middle" dominant-baseline="middle">信号量：一个计数器加 P 和 V 两个操作</text>
<rect class="b4" x="120" y="194" width="520" height="40" rx="9"/>
<text class="ts" x="380" y="214" text-anchor="middle" dominant-baseline="middle">原子指令与内存屏障：硬件提供的最小保证</text>
<text class="ta" x="380" y="254" text-anchor="middle">往下一层能表达更多，但出错的方式也多一个量级</text>
</svg>
<figcaption>图 3：业务代码应该停在最上面那一层，往下每一层都要有明确理由</figcaption>
</figure>

每往下一层，多出来的出错方式是具体的：

```text
并发容器   → 基本不会错，接口本身就是线程安全的
管程       → 可能错：忘了用 while 检查谓词、在持锁时阻塞
信号量     → 多一类错：P 和 V 的顺序、配对、漏掉一个 V
原子与屏障 → 再多一类：内存序选错、ABA 问题、活锁
```

所以选型的默认顺序应该是**从上往下**，而不是反过来：

- 能用并发队列解决的生产者消费者，就别自己拿信号量拼——前面那个顺序死锁的例子，用 `BlockingQueue` 根本不会发生。
- 需要表达复合条件时，用管程（锁 + 条件变量）。
- 只有在性能剖析**确实指向锁竞争**、而且改不了数据结构时，才考虑无锁。

**最后这一条值得强调**：无锁不等于更快。竞争不激烈时，一把普通互斥锁的开销只有几十纳秒，比无锁结构的重试循环还便宜；无锁真正的优势是在高竞争下不会有线程被挂起，以及没有优先级反转——**这两条才是选它的理由，而不是「听起来更快」**。
''')
)

print('os sched done')
