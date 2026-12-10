---
level: 进阶
tags: [调度算法, FCFS, SJF, RR, 优先级]
summary: FCFS、SJF、优先级与轮转调度的规则、优缺点与典型计算，理解抢占与非抢占的差异。
---

# 调度算法

> [!ABSTRACT] 一句话版本
> - 调度算法决定「下一个运行哪个进程」，目标通常是低延迟、高吞吐与公平。
> - FCFS 简单但短任务可能等很久；SJF 平均等待时间最优但需要预知运行时间。
> - RR 用时间片保证响应；优先级调度要处理饥饿与优先级反转。

## 一、算法对比

| 算法 | 抢占 | 特点 | 问题 |
| --- | --- | --- | --- |
| FCFS | 否 | 简单公平 | 短作业等待长（护航效应） |
| SJF | 可/否 | 平均等待最小 | 需预知时长，长作业饥饿 |
| 优先级 | 可/否 | 灵活 | 低优先级饥饿 |
| RR | 是 | 响应快 | 时间片难选 |
| 多级反馈队列 | 是 | 综合好 | 参数多 |

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：调度的基本循环">
<text class="ts" x="380" y="24" text-anchor="middle">调度算法是策略，队列是数据结构</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">就绪队列</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">按策略排序</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">选择</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">调度算法</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">分配 CPU</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">时间片/运行</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">事件</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">阻塞/完成</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">重新调度</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">回到队列</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">周转=完成-到达 · 等待=周转-服务</text>
</svg>
<figcaption>图 1：调度的基本循环</figcaption>
</figure>

## 二、时间片选择

时间片过大 → 退化为 FCFS，响应慢；时间片过小 → 切换开销占比高。

经验：略大于一次典型交互所需 CPU 时间。

## 三、多级反馈队列

多个就绪队列，优先级从高到低；新进程入高优先级队列，时间片用完降级；等待太久可升级（aging）。

<figure class="fig">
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
</figure>

> [!TIP] 为什么它好用
> 短作业在高优先级队列里很快跑完，长作业逐级下沉不霸占 CPU。**而且它不需要预知运行时间**——这正是 SJF 做不到的：SJF 要你事先知道每个作业要跑多久，多级反馈队列则靠"跑得久就降级"自动把长作业识别出来。
> aging（等太久升级）是防饿死的关键，少了它就退化成会饿死低优先级的普通优先级调度。

## 四、性能指标

```text
周转时间 = 完成时刻 - 到达时刻
带权周转 = 周转时间 / 服务时间
等待时间 = 周转时间 - 服务时间
响应比 = (等待 + 服务) / 服务
```

## 例子：RR 计算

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

## 深化：抢占与非抢占

- 非抢占：进程运行到结束或阻塞才让出 CPU。
- 抢占：更高优先级就绪或时间片到就切换。
- 抢占提高响应，但增加切换与公平性设计难度。

> [!TIP] SJF 的现实问题
> 准确预估运行时间很难，常用历史执行时间指数平均来近似。

## 进阶：调度与公平性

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

## 常见坑

1. 把周转时间当等待时间
2. 时间片越小越好
3. 忽略优先级饥饿
4. 认为 SJF 总能实现
5. 多级反馈队列不设 aging

## 自测题

> [!QUESTION] FCFS 的主要问题是什么？
> 短作业可能排在长作业后面等待很久，产生护航效应。

> [!QUESTION] SJF 的优点与缺点是什么？
> 平均等待时间最小；但需要预知服务时间，且长作业可能饥饿。

> [!QUESTION] RR 时间片过大或过小会怎样？
> 过大退化为 FCFS、响应变慢；过小导致频繁切换、开销占比高。

> [!QUESTION] 带权周转时间如何计算？
> 周转时间除以服务时间，用于衡量相对等待程度。
