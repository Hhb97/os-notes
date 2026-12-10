---
level: 进阶
tags: [信号量, PV 操作, 管程, 条件变量]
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

## 深化：wait 必须在循环中

- 虚假唤醒与多次通知会让单次 if 判断失效。
- 正确写法：`while (!condition) wait(c);`。
- 信号量没有条件变量这种语义，但也要注意顺序。

> [!TIP] 信号量初值怎么定
> 互斥设 1，同步等待设 0，资源池设资源数量。

## 进阶：信号量与条件变量不是一回事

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
