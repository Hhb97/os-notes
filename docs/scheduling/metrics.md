---
level: 进阶
tags: [调度指标, 等待时间, 周转时间, 响应比, 甘特图]
summary: 调度性能指标的定义与计算方法，通过甘特图系统化求解等待时间、周转时间与带权周转时间。
---

# 调度指标与计算

> [!ABSTRACT] 一句话版本
> - 调度计算题的关键是先画甘特图，再按定义逐项统计。
> - 到达时间与服务时间不同，周转与等待不能混用。
> - 响应比 HRRN 兼顾等待时间与短作业，但每次调度都要重算。

## 一、四个指标

```text
完成时刻 F_i
周转时间 T_i = F_i - 到达时间 A_i
等待时间 W_i = T_i - 服务时间 S_i
带权周转 = T_i / S_i
响应比 R = (等待时间 + 服务时间) / 服务时间
```

<figure class="fig">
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
</figure>

把指标画到甘特图上，关系就很清楚了：**周转时间从"到达"算起**（不是从开始运行算起），它减去真正占用 CPU 的服务时间，剩下的才是等待时间。

最常见的错法就是把服务时间当成周转时间，或者忘了进程是在不同时刻到达的。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：调度计算的标准流程">
<text class="ts" x="380" y="24" text-anchor="middle">先画甘特图，再套公式</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">到达时间</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">A_i</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">甘特图</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">确定完成时刻</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">周转时间</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">F_i - A_i</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">等待时间</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">T_i - S_i</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">平均值</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">汇总</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">周转=完成-到达 · 等待=周转-服务</text>
</svg>
<figcaption>图 1：调度计算的标准流程</figcaption>
</figure>

## 二、计算步骤

1. 按算法画出每个时间段的运行进程（甘特图）；
2. 从图中读出每个进程完成时刻；
3. 代入公式算周转与等待；
4. 求平均并按需算带权值。

## 三、常见错误

- 把服务时间当周转时间；
- 抢占调度未考虑新到达进程；
- RR 时间片边界算错；
- 忽略进程到达时间不一致。

## 四、HRRN

高响应比优先在每次调度时计算 R，选最大者。

短作业因 S 小而 R 高，长作业随等待增加 R 上升，兼顾两者。

> [!TIP] 非抢占
> HRRN 通常是非抢占式，不必在每个时间片重新计算。

## 例子：SJF 非抢占计算

```text
P1 到达0 服务7, P2 到达2 服务4, P3 到达4 服务1

甘特图：P1(0-7) | P3(7-8) | P2(8-12)
完成：P1=7, P2=12, P3=8
周转：P1=7, P2=10, P3=4
等待：P1=0, P2=6, P3=3
平均等待 = 3
```

## 深化：带权周转的意义

- 同样等待 10 ms，对 1 ms 作业和 100 ms 作业影响不同。
- 带权周转衡量相对等待程度，越接近 1 越好。

> [!TIP] 别忘抢占点
> 抢占式算法在新进程到达时必须检查是否抢占当前进程。

## 进阶：从题目到系统

课本调度算法是理想化模型，真实系统还考虑：

- 进程优先级与 nice 值；
- 多队列与调度类；
- I/O 密集任务补偿；
- 能耗与散热约束。

但计算方法一致：先确定运行顺序，再按定义统计。

## 常见坑

1. 把服务时间当周转时间
2. 忽略到达时间
3. RR 时间片边界错误
4. HRRN 每次都重算却当抢占式
5. 平均带权写成带权平均倒数

## 自测题

> [!QUESTION] 周转时间如何计算？
> 完成时刻减去到达时间。

> [!QUESTION] 等待时间与周转时间的关系是什么？
> 等待时间 = 周转时间 - 服务时间。

> [!QUESTION] 响应比公式是什么？
> (等待时间 + 服务时间) / 服务时间。

> [!QUESTION] 为什么调度计算要先画甘特图？
> 甘特图直观给出每个进程的运行区间与完成时刻，后续计算有据可依。
