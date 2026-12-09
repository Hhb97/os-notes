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
      (325,66,125,44,'分配CPU','时间片/运行','b3'),(475,66,125,44,'事件','阻塞/完成','b5'),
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
 example=('RR 计算', '''```text
进程 A(5), B(3), C(2)，时间片 q=2，同时到达

顺序：A(0-2) B(2-4) C(4-6) A(6-8) B(8-9) A(9-12)
完成：A=12, B=9, C=6
周转：A=12, B=9, C=6
平均周转 = 9
```'''),
 advanced=('调度与公平性', '''公平不是「人人运行时间相同」，而是满足策略目标：

- 加权公平队列按权重分配 CPU 份额；
- CFS 用虚拟运行时间（vruntime）选择最小者；
- 实时任务用独立调度类，避免与普通任务竞争。

理解「调度类」能把课本算法与现代 Linux 对上。''')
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
 example=('利用率判断', '''```text
三个周期任务：C1=1,T1=4; C2=2,T2=6; C3=2,T3=8
总利用率 U = 1/4 + 2/6 + 2/8 ≈ 0.92

EDF：U ≤ 1 → 可调度
RMS：n=3, 上界 = 3×(2^(1/3)-1) ≈ 0.78
     U=0.92 > 0.78 → 充分条件不满足（不代表一定不可调度）
```'''),
 advanced=('可调度性分析', '''RMS 的公式是**充分条件**：满足就一定可调度，不满足仍需精确分析。

精确分析要检查每个任务的响应时间：

```text
R_i = C_i + Σ ceil(R_i / T_j) × C_j   (j 优先级高于 i)
```

若所有 `R_i ≤ D_i`，则任务集可调度。这是硬实时系统验证的基础。''')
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
 example=('SJF 非抢占计算', '''```text
P1 到达0 服务7, P2 到达2 服务4, P3 到达4 服务1

甘特图：P1(0-7) | P3(7-8) | P2(8-12)
完成：P1=7, P2=12, P3=8
周转：P1=7, P2=10, P3=4
等待：P1=0, P2=6, P3=3
平均等待 = 3
```'''),
 advanced=('从题目到系统', '''课本调度算法是理想化模型，真实系统还考虑：

- 进程优先级与 nice 值；
- 多队列与调度类；
- I/O 密集任务补偿；
- 能耗与散热约束。

但计算方法一致：先确定运行顺序，再按定义统计。''')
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
 example=('错误示例', '''```c
int lock = 0;
if (lock == 0) lock = 1;   // 非原子！两个线程可能同时通过
// critical
lock = 0;
```

必须用原子指令（CAS/TSL）或标准库互斥量。'''),
 advanced=('内存屏障', '''即使使用原子变量，编译器与 CPU 也可能重排临界区内外的普通读写。

- 获取锁需要 acquire 语义，保证后续读写不被提前；
- 释放锁需要 release 语义，保证之前读写不被延后；
- C++/Java 的内存模型把这些语义暴露给程序员。

这是「逻辑上加锁正确但运行时出错」的常见原因。''')
)

write(
 'sync/semaphore-monitor','进阶',['信号量','PV操作','管程','条件变量'],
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
 example=('生产者消费者骨架', '''```c
semaphore empty = N, full = 0, mutex = 1;

producer() {
  P(empty); P(mutex);
  buffer[in] = item; in = (in+1)%N;
  V(mutex); V(full);
}
consumer() {
  P(full); P(mutex);
  item = buffer[out]; out = (out+1)%N;
  V(mutex); V(empty);
}
```'''),
 advanced=('信号量与条件变量不是一回事', '''信号量带"记忆"：V 发生在 P 之前，信号不会丢失（计数增加）。

条件变量不记忆：signal 时没有等待者，通知就丢失了。因此条件判断必须在锁内完成，并用 while 循环。

这个差异解释了为什么用信号量实现某些同步更简单，而条件变量需要配合状态变量。''')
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
 ['生产者先 P(mutex) 再 P(empty)', '读count 不加锁', '哲学家都先拿左叉',
  '忘记 V 操作', '把同步信号量当初值 1'],
 [('生产者消费者需要哪些信号量？',
   'empty（空槽数，初值 N）、full（满槽数，初值 0）与 mutex（互斥，初值 1）。'),
  ('为什么生产者不能先 P(mutex)？',
   '缓冲区满时生产者持锁等待 empty，消费者无法进入取数释放 empty，形成死锁。'),
  ('读者—写者问题的主要约束是什么？',
   '多个读者可同时读；写者必须互斥；读者与写者不能同时访问。'),
  ('哲学家进餐如何避免死锁？',
   '限制同时进餐人数、按编号顺序拿叉子，或用原子操作保证左右叉同时可用。')],
 example=('写者优先思路', '''```text
增加 wmutex 与 readcount 之外的写等待计数：
有写者等待时，新读者阻塞在 readSem 上；
最后一个读者离开时若写者在等，则唤醒一个写者。

权衡：读者并发下降，但写者不会长期饥饿。
```'''),
 advanced=('从 PV 到高级同步', '''这些经典问题在工程中通常用更高级的机制表达：

- 阻塞队列封装生产者消费者；
- 读写锁实现读者写者；
- 资源有序分配避免哲学家死锁。

考试写 PV 是为了训练「把约束变成同步操作」的能力，工程上应优先用成熟抽象。''')
)

print('os sched done')
