---
level: 进阶
tags: [信号量, PV操作, 管程, 条件变量]
summary: 信号量与管程的机制与用法，理解二元信号量、计数信号量与条件变量各自的适用场景。
---

# 信号量与管程

> [!ABSTRACT] 一句话版本
> - 信号量是整型计数器，P 申请、V 释放，原子执行。
> - 管程把共享数据与操作封装起来，同一时刻只允许一个进程进入，并用条件变量等待。
> - 信号量灵活但易写错；管程更结构化，是现代语言主流。

## 一、信号量

```c
P(S) { while (S <= 0); S--; }   // 申请
V(S) { S++; }                  // 释放
```

- **二元信号量** S∈{0,1}：等价互斥锁；
- **计数信号量**：控制多个同类资源；
- P/V 必须原子，通常由内核实现。

> [!WARNING] P 的顺序很关键
> 多个 P 顺序颠倒可能造成死锁；V 的顺序通常影响较小。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：信号量保护的临界区流程">
<text class="ts" x="380" y="24" text-anchor="middle">信号量是计数器，管程是结构化封装</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">共享数据</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">受保护资源</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">P 操作</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">申请/阻塞</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">临界区</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">访问资源</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">V 操作</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">释放/唤醒</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">下一个</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">进入临界区</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">P 申请 · V 释放 · 管程自带互斥</text>
</svg>
<figcaption>图 1：信号量保护的临界区流程</figcaption>
</figure>

## 二、管程

管程由局部变量、操作过程与初始化代码组成，编译器/运行时保证互斥进入。

条件变量提供等待/通知：

```text
wait(c)：释放管程并阻塞
 signal(c)：唤醒一个等待者
```

## 三、对比

| 维度 | 信号量 | 管程 |
| --- | --- | --- |
| 封装性 | 弱，全局可见 | 强，数据与操作封装 |
| 正确性 | 依赖程序员 | 语言/运行时保证互斥 |
| 灵活性 | 高 | 中 |
| 适用 | 内核、简单同步 | 高级语言并发编程 |

<figure class="fig">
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
</figure>

核心差别是**谁来保证互斥**：信号量把 P/V 交给程序员，写漏一个 `V` 就永久死锁；管程把互斥做进语言，进入管程自动加锁、离开自动释放，程序员只需要关心条件变量。

Java 的 `synchronized` 就是管程思路的直接体现——你不用写"释放"，出了代码块自动放。

## 四、常见模式

- 互斥：`P(mutex)...V(mutex)`；
- 同步：用初值 0 的信号量等待事件；
- 资源计数：初值为资源数。

## 例子：生产者消费者骨架

```c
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
```

## 深化：wait 必须在循环中

- 虚假唤醒与多次通知会让单次 if 判断失效。
- 正确写法：`while (!condition) wait(c);`。
- 信号量没有条件变量这种语义，但也要注意顺序。

> [!TIP] 信号量初值怎么定
> 互斥设 1，同步等待设 0，资源池设资源数量。

## 进阶：信号量与条件变量不是一回事

信号量带"记忆"：V 发生在 P 之前，信号不会丢失（计数增加）。

条件变量不记忆：signal 时没有等待者，通知就丢失了。因此条件判断必须在锁内完成，并用 while 循环。

这个差异解释了为什么用信号量实现某些同步更简单，而条件变量需要配合状态变量。

## 常见坑

1. P/V 不成对
2. 多个 P 顺序随意
3. 在管程外用 if 判断条件
4. 把信号量当普通变量读写
5. 忘记唤醒等待者

## 自测题

> [!QUESTION] P/V 操作的语义是什么？
> P 申请资源，S 减一，若 S≤0 则阻塞；V 释放资源，S 加一并可能唤醒等待者。

> [!QUESTION] 二元信号量与互斥量的关系是什么？
> 初值为 1 的二元信号量可以实现互斥，效果类似互斥锁。

> [!QUESTION] 管程相比信号量的优势是什么？
> 把共享数据与操作封装，互斥由语言或运行时保证，减少人为错误。

> [!QUESTION] 为什么条件变量 wait 要放在 while 中？
> 防止虚假唤醒或条件被其他线程改变，必须在循环中重新检查条件。
