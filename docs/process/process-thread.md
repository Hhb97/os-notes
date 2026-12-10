---
level: 基础
tags: [进程, 线程, PCB, 资源分配]
summary: 进程与线程的区别、进程控制块 PCB 的内容，以及为什么线程切换比进程切换更轻。
---

# 进程与线程

> [!ABSTRACT] 一句话版本
> - 进程是资源分配的基本单位，线程是 CPU 调度的基本单位。
> - 同一进程的线程共享地址空间、文件描述符等资源，但各有独立栈与寄存器上下文。
> - 进程切换要换地址空间；线程切换不换，因此更轻。

## 一、进程是什么

进程 = 程序 + 执行状态 + 资源。核心数据结构是 PCB，包含：

- 进程标识 PID、状态、优先级；
- 程序计数器、寄存器上下文；
- 内存管理信息（页表）；
- 文件描述符与 I/O 状态。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：进程内多线程共享资源但各有执行上下文">
<text class="ts" x="380" y="24" text-anchor="middle">进程管资源，线程管执行</text>
<rect class="b1" x="25" y="66" width="150" height="46" rx="9"/>
<rect class="b2" x="205" y="40" width="150" height="40" rx="9"/>
<rect class="b2" x="205" y="96" width="150" height="40" rx="9"/>
<rect class="b3" x="385" y="66" width="150" height="46" rx="9"/>
<rect class="b5" x="565" y="66" width="170" height="46" rx="9"/>
<line class="l" x1="175" y1="84" x2="205" y2="60" marker-end="url(#arr)"/>
<line class="l" x1="175" y1="90" x2="205" y2="116" marker-end="url(#arr)"/>
<line class="l" x1="355" y1="60" x2="385" y2="80" marker-end="url(#arr)"/>
<line class="l" x1="355" y1="116" x2="385" y2="92" marker-end="url(#arr)"/>
<line class="l" x1="535" y1="89" x2="565" y2="89" marker-end="url(#arr)"/>
<text class="ts" x="100" y="80" text-anchor="middle" dominant-baseline="middle">进程 A</text>
<text class="ts" x="100" y="99" text-anchor="middle" dominant-baseline="middle">地址空间/资源</text>
<text class="ts" x="280" y="51" text-anchor="middle" dominant-baseline="middle">线程 1</text>
<text class="ts" x="280" y="70" text-anchor="middle" dominant-baseline="middle">栈/寄存器</text>
<text class="ts" x="280" y="107" text-anchor="middle" dominant-baseline="middle">线程 2</text>
<text class="ts" x="280" y="126" text-anchor="middle" dominant-baseline="middle">栈/寄存器</text>
<text class="ts" x="460" y="80" text-anchor="middle" dominant-baseline="middle">共享</text>
<text class="ts" x="460" y="99" text-anchor="middle" dominant-baseline="middle">代码/数据/堆</text>
<text class="ts" x="650" y="80" text-anchor="middle" dominant-baseline="middle">调度器</text>
<text class="ts" x="650" y="99" text-anchor="middle" dominant-baseline="middle">按线程调度</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">线程切换不换页表 · 共享数据需要同步</text>
</svg>
<figcaption>图 1：进程内多线程共享资源但各有执行上下文</figcaption>
</figure>

## 二、线程是什么

线程是进程内的执行流，拥有：

- 独立：线程 ID、寄存器、栈、程序计数器；
- 共享：代码段、数据段、堆、文件描述符、信号处理。

<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：同一进程内线程独立的部分与共享的部分">
<text class="th" x="380" y="34" text-anchor="middle">同一进程内：什么共享，什么独立</text>
<rect class="bg" x="40" y="56" width="680" height="120" rx="10"/>
<text class="th" x="380" y="76" text-anchor="middle">进程地址空间</text>
<rect class="b3" x="60" y="90" width="200" height="34" rx="7"/>
<text class="ts" x="160" y="107" text-anchor="middle" dominant-baseline="middle">线程1：栈 · 寄存器 · PC</text>
<rect class="b3" x="280" y="90" width="200" height="34" rx="7"/>
<text class="ts" x="380" y="107" text-anchor="middle" dominant-baseline="middle">线程2：栈 · 寄存器 · PC</text>
<rect class="b3" x="500" y="90" width="200" height="34" rx="7"/>
<text class="ts" x="600" y="107" text-anchor="middle" dominant-baseline="middle">线程3：栈 · 寄存器 · PC</text>
<rect class="b2" x="60" y="130" width="640" height="34" rx="7"/>
<text class="ts" x="380" y="147" text-anchor="middle" dominant-baseline="middle">共享：代码段 · 数据段 · 堆 · 文件描述符 · 信号处理</text>
<rect class="bg" x="40" y="186" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="204" text-anchor="middle" dominant-baseline="middle">所以线程间传数据不用 IPC，直接读写共享内存——但必须自己加锁</text>
<text class="ts" x="380" y="224" text-anchor="middle" dominant-baseline="middle">进程间默认隔离，通信要走 IPC，但一个崩了不影响另一个</text>
</svg>
<figcaption>图 2：共享带来效率，也带来必须自己处理的同步问题</figcaption>
</figure>

**每个线程独立的只有栈、寄存器和 PC**——也就是"执行到哪儿"这件事；其余的代码、全局数据、堆、打开的文件全是共享的。

> [!NOTE] 共享带来的问题
> 线程间传数据不用 IPC，直接读写共享内存就行——但正因为如此，**必须自己加锁**。进程间默认隔离，通信要走 IPC（慢一些），换来的是一个崩溃不影响另一个。
> 这就是"线程快但危险、进程稳但笨重"的根源，两者没有优劣之分。

## 三、对比

| 维度 | 进程 | 线程 |
| --- | --- | --- |
| 资源 | 独立地址空间 | 共享进程资源 |
| 调度 | 传统上是单位 | 现代是单位 |
| 切换成本 | 高（换页表） | 低 |
| 崩溃影响 | 隔离 | 可能拖垮整个进程 |

## 四、什么时候用多线程

- I/O 密集任务重叠等待；
- 多核并行计算；
- 需要共享状态的协作任务。

但线程越多不一定越快，上下文切换与同步开销会抵消收益。

## 例子：创建线程

创建一个执行单元，三种方式的开销差两个数量级：

| 方式 | 典型耗时 | 要做什么 | 栈空间 |
| --- | --- | --- | --- |
| `fork` 新进程 | 约 100 μs | 复制页表、文件描述符表、信号表 | 独立地址空间 |
| `pthread_create` | 约 10 μs | 分配栈、注册到调度器 | 默认 8 MB（虚拟） |
| 协程 / 用户态线程 | 约 0.1 μs | 分配一小块栈，纯用户态 | 几 KB，可增长 |

**`fork` 那 100 μs 里，大头是页表复制。** 写时复制（COW）已经省掉了数据页的拷贝，但页表本身还是要复制一份——进程地址空间越大，`fork` 越慢。一个占用 10 GB 内存的进程 `fork` 一次可能要几毫秒。

这就是 `vfork` 和 `posix_spawn` 存在的理由：如果 `fork` 之后马上 `exec`，那份页表复制完全白做。

**线程的 8 MB 栈是虚拟地址空间，不是物理内存。** 实际只在用到时才分配物理页，所以一千个线程不会真的吃掉 8 GB。但虚拟地址空间在 32 位系统上是稀缺的——3 GB 用户空间除以 8 MB，理论上限只有 380 个线程，这是 32 位时代线程数受限的直接原因。

**协程那 0.1 μs 的代价是：它不是内核调度实体。** 一个协程阻塞在系统调用上，整个载体线程都会被挂起。所以协程框架必须把所有阻塞调用换成异步的——**这条约束才是协程真正的成本**，而不是那点切换开销。

## 深化：线程不是越多越好

- CPU 密集线程数超过核心数会频繁切换。
- 共享数据带来竞态，需要锁与同步设计。
- 一个线程崩溃可能导致整个进程退出。

> [!TIP] PCB 与 TCB
> 进程控制块 PCB 与线程控制块 TCB 分别保存进程与线程的状态信息。

## 进阶：用户级线程与内核级线程

三种线程模型的区别，全在「内核看得见几个」：

<figure class="fig">
<svg viewBox="0 0 760 282" class="dg" role="img" aria-label="图 3：一对一、多对一与多对多三种线程模型">
<text class="th" x="380" y="28" text-anchor="middle">内核看得见几个，决定了阻塞时会发生什么</text>
<rect class="bg" x="27" y="52" width="226" height="150" rx="10"/>
<text class="th" x="140" y="74" text-anchor="middle">一对一</text>
<text class="ts" x="140" y="104" text-anchor="middle">每个用户线程对应一个内核线程</text>
<text class="ts" x="140" y="128" text-anchor="middle">阻塞只影响它自己</text>
<text class="ts" x="140" y="152" text-anchor="middle">能真正并行</text>
<text class="ta" x="140" y="180" text-anchor="middle">主流做法</text>
<rect class="bg" x="267" y="52" width="226" height="150" rx="10"/>
<text class="th" x="380" y="74" text-anchor="middle">多对一</text>
<text class="ts" x="380" y="104" text-anchor="middle">多个用户线程共用一个内核线程</text>
<text class="ts" x="380" y="128" text-anchor="middle">一个阻塞，全部卡住</text>
<text class="ts" x="380" y="152" text-anchor="middle">用不了多核</text>
<text class="ta" x="380" y="180" text-anchor="middle">切换最快</text>
<rect class="bg" x="507" y="52" width="226" height="150" rx="10"/>
<text class="th" x="620" y="74" text-anchor="middle">多对多</text>
<text class="ts" x="620" y="104" text-anchor="middle">M 个用户线程映射到 N 个内核线程</text>
<text class="ts" x="620" y="128" text-anchor="middle">阻塞时可换载体</text>
<text class="ts" x="620" y="152" text-anchor="middle">调度器要做两层</text>
<text class="ta" x="620" y="180" text-anchor="middle">协程运行时走这条</text>
<text class="ta" x="380" y="226" text-anchor="middle">多对一的致命伤：一次文件读就能让整个进程停住</text>
<rect class="bg" x="40" y="240" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="257" text-anchor="middle" dominant-baseline="middle">所以协程运行时必须把阻塞调用全部换成异步的</text>
</svg>
<figcaption>图 3：第二列的问题不是「慢」，是一个线程能拖垮全部</figcaption>
</figure>

**多对多是协程方案的本质形态。** Go 的 goroutine、Java 的虚拟线程、各种协程库，都是在若干个内核线程上调度大量用户态执行单元。它们能成立，靠的是运行时把阻塞点全部接管了：

```text
网络 IO   → 底层换成 epoll，协程挂起而不是线程阻塞
休眠      → 换成定时器，不调 sleep
锁        → 换成运行时自己的实现，不用 pthread_mutex
文件 IO   → 最难的一块，很多运行时至今靠线程池兜底
```

最后一行是现实中的缺口：**文件 I/O 在多数系统上没有真正的异步接口**（`io_uring` 出现之前尤其如此），所以协程运行时通常把文件操作丢给一个独立的线程池。这意味着大量文件操作时，协程的优势会显著缩水。

判断一个协程方案靠不靠谱，看的就是这张表：**有没有哪一类阻塞调用是它没接管的**。漏掉一类，用户就会在某个场景下遇到「明明是协程，怎么全卡住了」。

## 常见坑

1. 认为线程有独立地址空间
2. 进程切换只保存 PC
3. 共享数据不加同步
4. 认为线程数等于加速比
5. 混淆 PCB 与 TCB

## 自测题

> [!QUESTION] 进程与线程的区别是什么？
> 进程是资源分配单位，有独立地址空间；线程是调度单位，共享进程资源但有自己的栈与上下文。

> [!QUESTION] PCB 包含什么？
> PID、状态、寄存器上下文、内存管理信息、文件描述符与优先级等。

> [!QUESTION] 为什么线程切换更轻？
> 同一进程内线程共享地址空间，切换时不需要换页表，只需保存/恢复少量上下文。

> [!QUESTION] 线程共享与独立的内容各有哪些？
> 共享代码、数据、堆、文件描述符；独立栈、寄存器、程序计数器与线程 ID。
