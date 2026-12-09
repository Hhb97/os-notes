---
level: 进阶
tags: [页面置换, LRU, FIFO, Belady, 抖动]
summary: 页面置换算法与抖动：OPT/FIFO/LRU/Clock 的缺页次数计算，以及工作集模型如何解释抖动。
---

# 页面置换与抖动

> [!ABSTRACT] 一句话版本
> - 缺页且内存满时必须淘汰一页；置换算法影响缺页率与性能。
> - OPT 理论最优但无法实现；LRU 近似最优但硬件开销大；FIFO 简单但可能出现 Belady 异常。
> - 抖动是频繁换入换出导致系统几乎不执行有效计算。

## 一、常见算法

| 算法 | 策略 | 特点 |
| --- | --- | --- |
| OPT | 淘汰未来最晚使用 | 最优，不可实现 |
| FIFO | 淘汰最早进入 | 简单，可能 Belady 异常 |
| LRU | 淘汰最近最久未用 | 近似最优，实现复杂 |
| Clock | 近似 LRU | 使用访问位，开销低 |

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：页面置换模拟的标准流程">
<text class="ts" x="380" y="24" text-anchor="middle">置换算法影响缺页率，工作集决定抖动</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">访问序列</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">页面引用串</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">命中？</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">在内存？</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">缺页</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">选择淘汰页</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">置换</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">更新集合</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">统计</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">缺页率</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">FIFO 会 Belady · LRU 近似最优 · 抖动要降多道度</text>
</svg>
<figcaption>图 1：页面置换模拟的标准流程</figcaption>
</figure>

## 二、Belady 异常

FIFO 中增加页框数反而可能导致缺页次数增加。这是 FIFO 特有的反常现象。

<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：FIFO 在页框增加时缺页次数反而上升的 Belady 异常">
<text class="th" x="380" y="34" text-anchor="middle">Belady 异常：FIFO 加页框反而多缺页</text>
<text class="tm" x="380" y="64" text-anchor="middle">访问串 1 2 3 4 1 2 5 1 2 3 4 5</text>
<text class="ts" x="40" y="110" dominant-baseline="middle">3 个页框</text>
<rect class="b3" x="160" y="92" width="200" height="36" rx="7"/>
<text class="tb" x="260" y="110" text-anchor="middle" dominant-baseline="middle">缺页 9 次</text>
<text class="ts" x="40" y="160" dominant-baseline="middle">4 个页框</text>
<rect class="b4" x="160" y="142" width="200" height="36" rx="7"/>
<text class="tb" x="260" y="160" text-anchor="middle" dominant-baseline="middle">缺页 10 次</text>
<text class="ta" x="400" y="160" dominant-baseline="middle">页框更多，缺页更多</text>
<rect class="bg" x="40" y="190" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="208" text-anchor="middle" dominant-baseline="middle">只有 FIFO 会这样，LRU 和 OPT 不会</text>
<text class="ts" x="380" y="228" text-anchor="middle" dominant-baseline="middle">原因是 FIFO 不满足栈性质：页框多时的驻留集不一定包含页框少时的</text>
</svg>
<figcaption>图 2：反直觉，但确实会发生——这也是 FIFO 很少被实际采用的原因</figcaption>
</figure>

根本原因是 FIFO **不满足栈性质**：页框数多时的驻留集，不一定包含页框数少时的驻留集。所以多出来的那个页框可能恰好把"马上要用的页"挤了出去。

LRU 和 OPT 都满足栈性质（页框越多，驻留的页只增不减），因此不会出现 Belady 异常。这也是 FIFO 在实际系统里很少被单独使用的原因。

## 三、抖动与工作集

**工作集**：进程最近一段时间访问的页面集合。

若所有进程工作集之和大于物理内存，就会频繁缺页、频繁换出，CPU 利用率反而下降。

解决：

- 降低多道程序度；
- 工作集模型调度；
- 增加内存或优化程序局部性。

## 四、计算题步骤

按访问序列逐项模拟，维护内存中页面集合；不在集合中即缺页，按算法选淘汰页，最后统计缺页次数与缺页率。

## 例子：FIFO 模拟

```text
访问序列：1 2 3 4 1 2 5 1 2 3 4 5，页框数 3

FIFO 队列变化（略），缺页 9 次
页框数 4 时 FIFO 缺页 10 次 → Belady 异常
LRU 页框数 3 缺页 10 次，页框数 4 缺页 8 次 → 无异常
```

## 深化：LRU 的实现

- 精确 LRU 需要链表或计数器，硬件成本高。
- Clock 算法用访问位近似，实际系统更常见。
- 访问位可以由硬件置位，也可以软件模拟。

> [!TIP] 缺页率不等于性能
> 每次缺页代价还取决于磁盘速度与是否写回脏页。

## 进阶：全局置换与局部置换

全局置换允许进程抢占其他进程的页框，可能导致被抢占进程抖动；局部置换只在自己的页框内淘汰，隔离性好但资源利用率低。

工作集模型本质上给每个进程设定「应有页框数」，在全局效率与局部公平之间折中。

## 常见坑

1. FIFO 认为页框越多缺页越少
2. LRU 与 OPT 混淆
3. 工作集理解成进程全部页面
4. 抖动时继续增加多道程序度
5. 缺页不区分脏页与干净页

## 自测题

> [!QUESTION] Belady 异常是什么？
> FIFO 置换中增加页框数反而导致缺页次数增加的现象。

> [!QUESTION] LRU 与 FIFO 的区别是什么？
> LRU 淘汰最近最久未用页面，FIFO 淘汰最早进入页面；LRU 更符合局部性且无 Belady 异常。

> [!QUESTION] 工作集是什么？
> 进程在最近一段时间内频繁访问的页面集合。

> [!QUESTION] 抖动如何缓解？
> 降低多道程序度、按工作集调度、增加内存或改善程序局部性。
