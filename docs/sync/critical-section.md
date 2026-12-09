---
level: 进阶
tags: [临界区, 互斥, 同步, 原子操作, Peterson]
summary: 临界区问题、互斥的四项要求与软硬件解决办法，理解为什么单纯加锁还不够。
---

# 临界区与互斥

> [!ABSTRACT] 一句话版本
> - 临界区是访问共享资源的代码段，必须保证同一时刻只有一个进程进入。
> - 互斥方案要满足：互斥、前进、有限等待，以及（弱/强）原子性假设。
> - 软件算法（Peterson）与硬件原语（TSL、Swap）是两种实现路径。

## 一、四项要求

1. **互斥**：同一时刻最多一个进程在临界区；
2. **前进**：临界区空时必须能选出一个进入者；
3. **有限等待**：请求者不会无限等待；
4. **无关性**：临界区外进程不影响其他进程。

<figure class="fig">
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
</figure>

把代码分成四段之后，四项要求各自落在哪一段就清楚了：**互斥**由进入区和退出区配合保证，**前进**要求临界区空时进入区不能把所有人都挡住，**有限等待**要求进入区不能让某个进程被无限插队，**无关性**则是说剩余区的进程不该影响别人。

排查同步 bug 时也按这个分段看：死锁多半是退出区漏了释放，饥饿多半是进入区的选择策略有偏。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：临界区的四段结构">
<text class="ts" x="380" y="24" text-anchor="middle">互斥是正确性要求，前进与有限等待是活性要求</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">进入区</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">申请许可</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">临界区</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">访问共享资源</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">退出区</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">释放许可</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">剩余区</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">其他计算</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">互斥</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">同一时刻1个</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">软件算法依赖原子读写 · 硬件原语更高效</text>
</svg>
<figcaption>图 1：临界区的四段结构</figcaption>
</figure>

## 二、软件方案 Peterson

用两个数组 `flag[]` 与变量 `turn` 表达「我想进」和「轮到谁」。

```c
flag[i] = true; turn = j;
while (flag[j] && turn == j);
// critical section
flag[i] = false;
```

满足互斥、前进与有限等待，但只适合两个进程。

## 三、硬件支持

**关中断**：简单但只适合单核，且滥用会影响中断响应。

**TSL/Test-and-Set**：原子地读取并置位，配合忙等实现锁。

**Swap**：原子交换两个变量。

> [!CAUTION] 忙等浪费 CPU
> 硬件原语实现自旋锁适合短临界区；长临界区应阻塞等待。

## 四、应用层建议

优先使用语言/库提供的互斥量，而不是自己实现算法；理解底层机制是为了正确选择锁与避免死锁。

## 例子：错误示例

```c
int lock = 0;
if (lock == 0) lock = 1;   // 非原子！两个线程可能同时通过
// critical
lock = 0;
```

必须用原子指令（CAS/TSL）或标准库互斥量。

## 深化：忙等与阻塞

- 自旋锁在等待时不让出 CPU，适合极短临界区。
- 互斥量在等待时阻塞进程，适合长临界区。
- 单核上自旋等待毫无意义，因为持有者无法运行。

> [!TIP] 原子性假设
> Peterson 算法依赖读写操作的原子性；编译器与 CPU 重排可能破坏假设。

## 进阶：内存屏障

即使使用原子变量，编译器与 CPU 也可能重排临界区内外的普通读写。

- 获取锁需要 acquire 语义，保证后续读写不被提前；
- 释放锁需要 release 语义，保证之前读写不被延后；
- C++/Java 的内存模型把这些语义暴露给程序员。

这是「逻辑上加锁正确但运行时出错」的常见原因。

## 常见坑

1. 单核上用自旋锁等长临界区
2. 忘在退出区释放锁
3. 用普通布尔变量实现互斥
4. 临界区内做长 I/O
5. 忽略编译器/CPU 重排

## 自测题

> [!QUESTION] 临界区问题的四项要求是什么？
> 互斥、前进、有限等待与进程无关性。

> [!QUESTION] Peterson 算法依赖什么？
> flag 数组与 turn 变量，以及读写操作的原子性；适合两个进程。

> [!QUESTION] 自旋锁与互斥量的区别是什么？
> 自旋锁忙等、不阻塞，适合短临界区；互斥量阻塞等待，适合长临界区。

> [!QUESTION] 为什么单核上自旋等待不合适？
> 持有锁的进程无法在等待期间运行，只会白白浪费 CPU 时间片。
