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

```text
用户程序 read(fd, buf, n)
  → libc 封装
  → syscall 指令陷入内核
  → 内核检查 fd 权限，调用文件系统
  → 数据从内核缓冲复制到用户 buf
  → 返回用户态，恢复现场
```

## 深化：频繁系统调用很贵

- 每次陷入都要保存/恢复现场与切换权限。
- 缓冲批量系统调用能显著降低开销。
- 用户态网络协议栈（如 DPDK）正是绕过内核开销的思路。

> [!TIP] 异常与中断区别
> 异常由当前指令同步产生；中断与当前指令无直接关系。

## 进阶：系统调用成本优化

优化方向：

- vDSO 把部分只读内核数据映射到用户态，避免陷入；
- io_uring 用环形队列批量提交 I/O，减少系统调用次数；
- 用户态驱动（DPDK/SPDK）绕过内核协议栈。

这些本质都是「减少用户态/内核态往返」。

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
