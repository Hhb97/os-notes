---
level: 基础
tags: [操作系统结构, 内核, 系统调用, 中断, 用户态内核态]
summary: 操作系统的内核结构、系统调用与陷入机制，理解用户态/核心态切换为什么是必要开销。
---

# 操作系统概念与结构

> [!ABSTRACT] 一句话版本
> - OS 是运行在硬件上的系统软件，为应用提供抽象与资源管理。
> - 用户态通过系统调用陷入核心态；切换伴随上下文保存与权限检查。
> - 宏内核功能集中、性能好；微内核只保留最小机制、稳定性好但通信开销大。

## 一、OS 的两种视角

- **向上**：提供进程、文件、设备、虚拟内存等抽象；
- **向下**：管理 CPU、内存、磁盘、网卡等资源。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：系统调用的陷入与返回路径">
<text class="ts" x="380" y="24" text-anchor="middle">用户态与核心态的边界是保护机制</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">用户程序</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">库函数</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">系统调用</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">陷入指令</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">内核态</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">权限检查</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">服务例程</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">文件/进程/网络</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">返回</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">恢复现场</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">宏内核重性能 · 微内核重隔离 · 切换有成本</text>
</svg>
<figcaption>图 1：系统调用的陷入与返回路径</figcaption>
</figure>

## 二、内核结构

| 结构 | 特点 |
| --- | --- |
| 宏内核 | 文件系统、驱动、网络都在内核态，调用快但体积大 |
| 微内核 | 仅调度与 IPC 在内核，服务在用户态，可靠但通信多 |
| 混合内核 | 折中，现代系统常见 |

<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：系统调用在用户态与内核态之间的往返路径">
<text class="th" x="380" y="34" text-anchor="middle">系统调用：一次用户态与内核态的往返</text>
<rect class="b1" x="110" y="66" width="150" height="40" rx="8"/>
<text class="ts" x="185" y="86" text-anchor="middle" dominant-baseline="middle">① 应用调用</text>
<line class="ld" x1="40" y1="116" x2="720" y2="116"/>
<text class="ts" x="45" y="106" dominant-baseline="middle">用户态</text>
<text class="ts" x="45" y="130" dominant-baseline="middle">内核态</text>
<line class="la" x1="260" y1="86" x2="300" y2="126" marker-end="url(#arr-a)"/>
<rect class="b3" x="300" y="126" width="150" height="40" rx="8"/>
<text class="ts" x="375" y="146" text-anchor="middle" dominant-baseline="middle">② trap 入内核</text>
<line class="l" x1="450" y1="146" x2="490" y2="146" marker-end="url(#arr)"/>
<rect class="b3" x="490" y="126" width="150" height="40" rx="8"/>
<text class="ts" x="565" y="146" text-anchor="middle" dominant-baseline="middle">③ 执行服务</text>
<line class="la" x1="610" y1="126" x2="610" y2="108" marker-end="url(#arr-a)"/>
<rect class="b1" x="560" y="66" width="170" height="40" rx="8"/>
<text class="ts" x="645" y="86" text-anchor="middle" dominant-baseline="middle">④ 返回用户态</text>
<rect class="bg" x="40" y="180" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="198" text-anchor="middle" dominant-baseline="middle">陷入不是函数调用：要切换特权级、换栈、保存现场，开销高一两个数量级</text>
<text class="ts" x="380" y="218" text-anchor="middle" dominant-baseline="middle">所以频繁小调用要考虑批量化，比如 readv/writev、io_uring</text>
</svg>
<figcaption>图 2：那条虚线就是特权级边界，每跨一次都要付代价</figcaption>
</figure>

宏内核和微内核的差别，落到实处就是**这条虚线要跨几次**：宏内核里文件系统、驱动都在内核态，一次读文件跨一次边界；微内核里它们是用户态服务进程，同样一次读文件可能要跨好几次（应用 → 内核 → 文件服务 → 内核 → 应用）。

这就是微内核"可靠但通信多"的来源——服务崩了不会拖垮内核，代价是边界跨得更频繁。

## 三、系统调用

应用调用库函数 → 陷入指令（trap/syscall）→ 保存现场 → 查系统调用号 → 内核服务 → 返回。

> [!NOTE] 陷入不是函数调用
> 用户态到核心态需要硬件权限切换，开销远高于普通函数。

## 四、中断与异常

- 中断：外部设备异步通知；
- 异常：指令执行中的同步事件（缺页、除零）；
- 陷入：程序主动请求内核服务。

三者都会进入内核，但触发原因不同。

## 例子：一次 read 的路径

`read(fd, buf, 4096)` 从发起到返回，各层分别花多久：

```text
用户态 → 内核态（syscall 指令、参数校验）     约 0.2 μs
VFS 层解析 fd、找到 inode                     约 0.1 μs
查页缓存
  命中  → 从内核页拷到用户 buf               约 1.0 μs
  未命中 → 走文件系统 + 块层 + 驱动 + 设备
           机械盘                            约 10000 μs
           固态盘                            约  100 μs
```

**页缓存命中时总共约 1.3 μs，未命中走 SSD 约 100 μs，差了近百倍。**

这解释了两件事：

**一、为什么页缓存命中率是文件 I/O 最重要的指标。** 命中率从 99% 降到 95%，平均耗时从 `0.99×1.3 + 0.01×100 = 2.3 μs` 变成 `0.95×1.3 + 0.05×100 = 6.2 μs`，慢了快三倍——**四个百分点换来三倍**，和前面 Cache 那一页是同一个形状。

**二、为什么小而频繁的 read 很亏。** 系统调用那 0.2 μs 是固定开销，读 4 字节和读 4 KB 都要付。一个按字节读文件的程序，每读一字节付 0.3 μs，读 1 MB 要 0.3 秒；换成一次读 64 KB，只要 16 次系统调用，总共几十微秒。

**所以 `fread` 这类带缓冲的库函数不是多此一举**——它存在的全部理由就是把 N 次系统调用攒成一次。直接用 `read` 逐字节读，等于主动放弃了这层优化。

## 深化：频繁系统调用很贵

- 每次陷入都要保存/恢复现场与切换权限。
- 缓冲批量系统调用能显著降低开销。
- 用户态网络协议栈（如 DPDK）正是绕过内核开销的思路。

> [!TIP] 异常与中断区别
> 异常由当前指令同步产生；中断与当前指令无直接关系。

## 进阶：系统调用成本优化

那 0.2 μs 的系统调用开销，近年其实变贵了：

<figure class="fig">
<svg viewBox="0 0 760 274" class="dg" role="img" aria-label="图 3：一次 read 各层耗时与页缓存命中与否的差距">
<text class="th" x="380" y="28" text-anchor="middle">命中页缓存与否，差了近百倍</text>
<text class="ts" x="24" y="76" dominant-baseline="middle">进出内核</text>
<rect class="b1" x="170" y="62" width="30" height="26" rx="4"/>
<text class="ts" x="208" y="76" dominant-baseline="middle">约 0.2 微秒，固定开销，读多读少都要付</text>
<text class="ts" x="24" y="112" dominant-baseline="middle">VFS 与查缓存</text>
<rect class="b2" x="170" y="98" width="18" height="26" rx="4"/>
<text class="ts" x="196" y="112" dominant-baseline="middle">约 0.1 微秒</text>
<text class="ts" x="24" y="148" dominant-baseline="middle">命中，拷到用户区</text>
<rect class="b2" x="170" y="134" width="150" height="26" rx="4"/>
<text class="ts" x="328" y="148" dominant-baseline="middle">约 1.0 微秒，合计约 1.3 微秒</text>
<text class="ts" x="24" y="184" dominant-baseline="middle">未命中，走固态盘</text>
<rect class="b4" x="170" y="170" width="520" height="26" rx="4"/>
<text class="ts" x="430" y="184" text-anchor="middle" dominant-baseline="middle">约 100 微秒</text>
<text class="ta" x="380" y="220" text-anchor="middle">命中率从 99% 掉到 95%，平均耗时就从 2.3 涨到 6.2 微秒</text>
<rect class="bg" x="40" y="234" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="251" text-anchor="middle" dominant-baseline="middle">所以带缓冲的库函数不是多此一举，它省的是固定开销那一项</text>
</svg>
<figcaption>图 3：最上面那条很短的格子，乘以调用次数之后往往最贵</figcaption>
</figure>

**幽灵与熔断漏洞的缓解措施，让系统调用贵了一截。** KPTI（内核页表隔离）要求每次进出内核都切换页表，顺带刷掉部分 TLB；加上各种间接分支屏障，一次系统调用的开销在部分负载上涨了两到三倍。这是 2018 年之后很多 I/O 密集型服务莫名变慢的原因。

工程上有三条减少系统调用次数的常用手段：

- **批量接口。** `readv` / `writev` 一次传多个缓冲区；`epoll_wait` 一次返回多个就绪事件。一次调用办多件事，固定开销被摊薄。
- **内存映射。** `mmap` 之后读文件变成读内存，不再走系统调用；代价是缺页处理，而且文件变化的语义更微妙。
- **异步与轮询接口。** `io_uring` 用一对共享内存的环形队列提交和收割请求，高负载下可以完全不进内核——**这正好对应前面「中断频率太高就上 DMA」的同一个思路，只是发生在软件层**。

反过来，`vDSO` 是另一个方向的优化：把 `gettimeofday` 这类不需要特权的调用做成用户态可直接读的内存页，**连那 0.2 μs 都省掉**。

## 常见坑

1. 把系统调用当普通函数调用
2. 混淆中断与异常
3. 认为微内核一定更好
4. 忽略用户态/内核态切换成本
5. 把库函数都当系统调用

## 自测题

> [!QUESTION] 操作系统的两种视角是什么？
> 向上提供抽象，向下管理资源。

> [!QUESTION] 系统调用为什么要陷入内核？
> 用户态无权直接访问受保护资源，必须通过受控入口进入核心态。

> [!QUESTION] 宏内核与微内核的区别是什么？
> 宏内核把多数服务放在内核态，性能高但耦合紧；微内核只保留最小机制，服务在用户态，可靠但通信开销大。

> [!QUESTION] 中断、异常与陷入的区别是什么？
> 中断来自外部设备且异步；异常由指令同步触发；陷入是程序主动请求内核服务。
