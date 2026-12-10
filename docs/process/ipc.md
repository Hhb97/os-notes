---
level: 进阶
tags: [进程通信, 管道, 消息队列, 共享内存, 信号]
summary: 进程通信方式对比：管道、消息队列、共享内存、信号量与套接字的适用场景与开销。
---

# 进程通信

> [!ABSTRACT] 一句话版本
> - 进程地址空间隔离，通信必须通过内核提供的机制或共享区域。
> - 管道与消息队列由内核中转，简单但涉及拷贝；共享内存最快但要自己同步。
> - 套接字可跨机器，是网络服务的基础抽象。

## 一、常见方式

| 方式 | 特点 | 适合 |
| --- | --- | --- |
| 管道 | 字节流、单向、亲缘进程 | 简单流水线 |
| 命名管道 | 有路径名，无亲缘也可 | 本机简单通信 |
| 消息队列 | 有结构的消息，内核缓冲 | 异步小消息 |
| 共享内存 | 映射同一物理页，无内核拷贝 | 大数据量 |
| 信号量 | 同步计数 | 配合共享内存 |
| 套接字 | 可跨网络 | 通用网络服务 |

<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 1：管道需要两次拷贝，共享内存零拷贝">
<text class="th" x="380" y="34" text-anchor="middle">IPC 的代价差别在拷贝次数</text>
<text class="ts" x="40" y="80" dominant-baseline="middle">管道 / 消息队列</text>
<text class="ts" x="320" y="54" text-anchor="middle">拷贝</text>
<text class="ts" x="470" y="54" text-anchor="middle">拷贝</text>
<rect class="b1" x="190" y="62" width="110" height="36" rx="7"/>
<text class="ts" x="245" y="80" text-anchor="middle" dominant-baseline="middle">进程 A</text>
<line class="la" x1="300" y1="80" x2="340" y2="80" marker-end="url(#arr-a)"/>
<rect class="b3" x="340" y="62" width="110" height="36" rx="7"/>
<text class="ts" x="395" y="80" text-anchor="middle" dominant-baseline="middle">内核缓冲</text>
<line class="la" x1="450" y1="80" x2="490" y2="80" marker-end="url(#arr-a)"/>
<rect class="b1" x="490" y="62" width="110" height="36" rx="7"/>
<text class="ts" x="545" y="80" text-anchor="middle" dominant-baseline="middle">进程 B</text>
<text class="ta" x="620" y="80" dominant-baseline="middle">2 次拷贝</text>
<text class="ts" x="40" y="150" dominant-baseline="middle">共享内存</text>
<rect class="b1" x="190" y="132" width="110" height="36" rx="7"/>
<text class="ts" x="245" y="150" text-anchor="middle" dominant-baseline="middle">进程 A</text>
<line class="ld" x1="300" y1="150" x2="340" y2="150"/>
<rect class="b2" x="340" y="132" width="110" height="36" rx="7"/>
<text class="ts" x="395" y="150" text-anchor="middle" dominant-baseline="middle">同一物理页</text>
<line class="ld" x1="450" y1="150" x2="490" y2="150"/>
<rect class="b1" x="490" y="132" width="110" height="36" rx="7"/>
<text class="ts" x="545" y="150" text-anchor="middle" dominant-baseline="middle">进程 B</text>
<text class="ta" x="620" y="150" dominant-baseline="middle">0 次拷贝</text>
<rect class="bg" x="40" y="186" width="680" height="32" rx="9"/>
<text class="ts" x="380" y="202" text-anchor="middle" dominant-baseline="middle">共享内存最快，但同步要自己做——省下的拷贝换成了加锁的复杂度</text>
</svg>
<figcaption>图 1：选哪种 IPC，本质是在"拷贝开销"和"同步复杂度"之间选</figcaption>
</figure>

> [!TIP] 最快的不一定最省心
> 管道和消息队列都要**两次拷贝**（发送方 → 内核缓冲 → 接收方），内核顺带帮你做了同步；共享内存是**零拷贝**，两个进程映射同一块物理页，但同步要完全自己做。
> 选哪种本质是在「拷贝开销」和「同步复杂度」之间选——数据量小的时候，管道省心得多。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 2：内核中转与共享内存两条通信路径">
<text class="ts" x="380" y="24" text-anchor="middle">通信方式的核心差异是「拷贝次数与同步责任」</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="475" y1="66" x2="625" y2="66" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">进程 A</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">写消息</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">内核缓冲</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">管道/队列</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">进程 B</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">读消息</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">共享内存</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">绕过内核</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">同步</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">信号量</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">小消息用队列 · 大数据用共享内存 · 跨机用套接字</text>
</svg>
<figcaption>图 2：内核中转与共享内存两条通信路径</figcaption>
</figure>

## 二、管道细节

管道缓冲区满时写阻塞，空时读阻塞；写端关闭后读返回 EOF。

经典用法：`producer | consumer`，内核负责缓冲与唤醒。

## 三、共享内存

两个进程把同一物理页映射到各自地址空间，写入对方可见。

必须与信号量或原子操作配合，否则出现竞态。

## 四、选择标准

- 数据量：大用共享内存，小用消息；
- 关系：无亲缘用命名管道或套接字；
- 跨机：只能套接字；
- 同步复杂度：消息机制自带阻塞语义，更省心。

## 例子：典型组合

传同样 1 MB 数据，几种 IPC 方式的实际代价：

| 方式 | 拷贝次数 | 典型耗时 | 适合 |
| --- | --- | --- | --- |
| 管道 / FIFO | 2 次（用户→内核→用户） | 约 200 μs | 少量数据、父子进程 |
| UNIX 域套接字 | 2 次 | 约 250 μs | 本机、要双向、要多路复用 |
| 消息队列 | 2 次 | 约 220 μs | 要消息边界、要优先级 |
| **共享内存** | **0 次** | **约 10 μs** | 大数据量、高频 |
| 信号 | — | 约 2 μs | 只传「发生了某事」，不传数据 |

**共享内存快一个数量级，因为它根本不拷贝。** 两个进程把同一块物理内存映射进各自的地址空间，写进去对方立刻能看到。

但它的代价也最大：**共享内存不自带同步**。两个进程同时写同一个位置就是数据竞争，所以必须自己配一套同步机制（通常是放在共享内存里的信号量或自旋锁）。而前面几种方式的「读写原子性」是内核保证的。

所以实际选型基本是这样：

```text
数据量小、频率低        → 管道或套接字，简单可靠
要跨机器               → 套接字，别的都不行
数据量大、频率高        → 共享内存 + 独立的同步机制
只是通知一声            → 信号或 eventfd
```

**最后一条值得单独说**：很多场景其实不需要传数据，只需要「通知对方去看一下」。用 `eventfd` 或管道传一个字节，比传完整数据简单得多，而且能和 `epoll` 配合——这是很多高性能服务里「共享内存放数据 + eventfd 发通知」这种组合的由来。

## 深化：管道与消息队列

- 管道是字节流，没有消息边界；消息队列保留边界。
- 管道缓冲区有限，写满会阻塞。
- 多个写者同时写一条管道时，小于 PIPE_BUF 的写入是原子的。

> [!TIP] 共享内存的风险
> 一个进程写坏共享数据会直接影响另一个进程，隔离性差。

## 进阶：零拷贝通信

把一个文件通过网络发出去，传统写法要四次拷贝：

<figure class="fig">
<svg viewBox="0 0 760 286" class="dg" role="img" aria-label="图 3：传统读写与零拷贝在拷贝次数和上下文切换上的差别">
<text class="th" x="380" y="28" text-anchor="middle">同一件事，拷贝四次还是两次</text>
<text class="ts" x="24" y="80" dominant-baseline="middle">传统 read 加 write</text>
<rect class="b4" x="150" y="62" width="130" height="36" rx="6"/>
<text class="ts" x="215" y="80" text-anchor="middle" dominant-baseline="middle">盘到内核缓冲</text>
<rect class="b4" x="286" y="62" width="130" height="36" rx="6"/>
<text class="ts" x="351" y="80" text-anchor="middle" dominant-baseline="middle">内核到用户</text>
<rect class="b4" x="422" y="62" width="130" height="36" rx="6"/>
<text class="ts" x="487" y="80" text-anchor="middle" dominant-baseline="middle">用户到内核</text>
<rect class="b4" x="558" y="62" width="130" height="36" rx="6"/>
<text class="ts" x="623" y="80" text-anchor="middle" dominant-baseline="middle">内核到网卡</text>
<text class="ts" x="380" y="118" text-anchor="middle">四次拷贝，四次用户态与内核态之间的切换</text>
<text class="ts" x="24" y="166" dominant-baseline="middle">sendfile</text>
<rect class="b2" x="150" y="148" width="200" height="36" rx="6"/>
<text class="ts" x="250" y="166" text-anchor="middle" dominant-baseline="middle">盘到内核缓冲</text>
<rect class="b2" x="356" y="148" width="200" height="36" rx="6"/>
<text class="ts" x="456" y="166" text-anchor="middle" dominant-baseline="middle">内核缓冲到网卡</text>
<text class="ts" x="380" y="204" text-anchor="middle">两次拷贝，两次切换，数据完全不进用户态</text>
<text class="ta" x="380" y="238" text-anchor="middle">省掉的那两次，正是数据量最大、最没必要的两次</text>
<rect class="bg" x="40" y="252" width="680" height="28" rx="9"/>
<text class="ts" x="380" y="266" text-anchor="middle" dominant-baseline="middle">代价：用户程序碰不到数据，没法在中间做加密或压缩</text>
</svg>
<figcaption>图 3：零拷贝的前提是「你不需要看这些数据」</figcaption>
</figure>

**最后那句话是零拷贝唯一的硬约束。** 如果要在发送前压缩、加密、改协议头，数据就必须进用户态，`sendfile` 就用不了。所以它最典型的场景是静态文件服务器和消息中间件——**原样转发，不做加工**。

几种常见的零拷贝手段，省掉的东西不同：

| 手段 | 省掉什么 | 限制 |
| --- | --- | --- |
| `sendfile` | 两次拷贝、两次切换 | 源必须是文件，不能改内容 |
| `mmap` + `write` | 一次拷贝 | 仍有两次切换，且缺页会抖 |
| `splice` | 两次拷贝 | 需要管道做中转 |
| DMA 分散聚集 | 连「内核到网卡」那次也省 | 需要网卡支持 |

最后一行是真正的「零」拷贝：网卡直接从内核页缓存里读数据，CPU 一个字节都不搬。这时候整条路径上 CPU 只负责下指令——**和前面 I/O 那一章说的「DMA 让控制器自己搬」是同一回事，只是搬的对象从磁盘换成了网卡**。

## 常见坑

1. 用共享内存却不做同步
2. 把管道当有消息边界
3. 无亲缘进程用匿名管道
4. 跨机器通信用消息队列
5. 认为套接字只能本地通信

## 自测题

> [!QUESTION] 进程通信为什么需要内核介入？
> 进程地址空间隔离，默认互相不可见；内核提供受控的共享或中转机制。

> [!QUESTION] 管道与共享内存的主要区别是什么？
> 管道由内核缓冲并涉及数据拷贝；共享内存映射同一物理页，无内核拷贝但需自行同步。

> [!QUESTION] 消息队列与管道的区别是什么？
> 消息队列保留消息边界并支持按类型接收；管道是字节流。

> [!QUESTION] 为什么跨机器通信通常用套接字？
> 套接字封装网络协议栈，支持不同主机上的进程通信。
