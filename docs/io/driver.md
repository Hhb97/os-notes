---
level: 基础
tags: [I/O系统, 设备驱动, 设备独立性, 中断]
summary: I/O 系统的层次结构、设备驱动程序的作用与设备独立性，理解为什么应用不直接操作硬件。
---

# I/O 系统与设备驱动

> [!ABSTRACT] 一句话版本
> - I/O 系统分层：用户层 → 设备独立层 → 驱动层 → 中断处理 → 硬件。
> - 驱动把通用系统调用翻译成设备特定命令，屏蔽硬件差异。
> - 设备独立性让应用用同一套接口操作不同设备。

## 一、层次结构

```text
应用程序 → 系统调用 → 设备独立层 → 驱动程序 → 控制器 → 设备
                     ↑                       ↓
                   命名/保护              中断处理
```

设备独立层提供统一命名、缓冲、错误报告与权限检查。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：I/O 系统的分层与中断回路">
<text class="ts" x="380" y="24" text-anchor="middle">驱动是硬件差异的隔离层</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">应用</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">read/write</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">设备独立层</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">命名/缓冲</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">驱动</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">设备命令</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">中断处理</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">完成通知</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">硬件</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">控制器/设备</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">块/字符/网络设备语义不同 · 中断负责完成通知</text>
</svg>
<figcaption>图 1：I/O 系统的分层与中断回路</figcaption>
</figure>

## 二、驱动做什么

- 初始化设备与寄存器；
- 把读写请求转成设备命令；
- 处理中断与错误；
- 管理 DMA 缓冲区与队列。

<figure class="fig">
<svg viewBox="0 0 760 270" class="dg" role="img" aria-label="图 2：同一个 read 调用由设备独立层分发到不同驱动">
<text class="th" x="380" y="34" text-anchor="middle">设备独立性：同一个 read()，不同的驱动</text>
<rect class="b1" x="280" y="60" width="200" height="40" rx="9"/>
<text class="tm" x="380" y="80" text-anchor="middle" dominant-baseline="middle">read(fd, buf, n)</text>
<line class="l" x1="380" y1="100" x2="380" y2="122" marker-end="url(#arr)"/>
<rect class="b2" x="240" y="124" width="280" height="40" rx="9"/>
<text class="ts" x="380" y="144" text-anchor="middle" dominant-baseline="middle">设备独立层：按 fd 找到驱动</text>
<line class="la" x1="300" y1="164" x2="190" y2="188" marker-end="url(#arr-a)"/>
<line class="la" x1="380" y1="164" x2="380" y2="188" marker-end="url(#arr-a)"/>
<line class="la" x1="460" y1="164" x2="570" y2="188" marker-end="url(#arr-a)"/>
<rect class="b3" x="90" y="190" width="180" height="36" rx="8"/>
<text class="ts" x="180" y="208" text-anchor="middle" dominant-baseline="middle">磁盘驱动</text>
<rect class="b3" x="290" y="190" width="180" height="36" rx="8"/>
<text class="ts" x="380" y="208" text-anchor="middle" dominant-baseline="middle">终端驱动</text>
<rect class="b3" x="490" y="190" width="180" height="36" rx="8"/>
<text class="ts" x="580" y="208" text-anchor="middle" dominant-baseline="middle">网卡驱动</text>
<rect class="bg" x="40" y="236" width="680" height="28" rx="9"/>
<text class="ts" x="380" y="250" text-anchor="middle" dominant-baseline="middle">应用不用知道背后是什么设备，这是 UNIX「一切皆文件」的基础</text>
</svg>
<figcaption>图 2：设备独立层挡住了差异，驱动才是真正懂硬件的那一层</figcaption>
</figure>

**驱动存在的意义，是让上层不必知道硬件差异。** 应用调一个 `read()`，设备独立层按 fd 找到对应的驱动，剩下的寄存器操作、命令格式、中断处理全由驱动封装。

这正是 UNIX「一切皆文件」能成立的基础——磁盘、终端、网卡、甚至管道，在应用眼里都是可以 `read` / `write` 的 fd。

## 三、设备分类

| 类型 | 特点 | 例子 |
| --- | --- | --- |
| 块设备 | 按块寻址，可随机访问 | 磁盘 |
| 字符设备 | 按字节流访问 | 键盘、串口 |
| 网络设备 | 面向报文 | 网卡 |

> [!NOTE] 统一接口不等于统一行为
> 不同设备语义差异仍需驱动处理。

## 四、I/O 控制方式

程序查询 → 中断驱动 → DMA → 通道/专用处理器。

演进方向是减少 CPU 对数据搬运的参与。

## 例子：一次 read 的分层

```text
应用 read(fd, buf, n)
  → 系统调用入口
  → 设备独立层检查权限与缓冲
  → 驱动把请求转成设备命令
  → 设备完成并中断
  → 中断处理标记完成，唤醒等待进程
  → 数据返回用户缓冲
```

## 深化：驱动在内核态

- 驱动Bug可能导致内核崩溃，比普通应用危害大。
- 用户态驱动框架（如 UIO/DPDK）降低内核风险但增加复杂度。
- 驱动要做严格的输入校验与错误处理。

> [!TIP] 设备文件
> Unix 把设备抽象为文件，应用用 open/read/ioctl 统一访问。

## 进阶：异步 I/O 与轮询

传统 I/O 用中断通知，但高频设备下中断本身成为开销。优化方向：

- 轮询模式驱动（DPDK/SPDK）主动检查完成队列；
- io_uring 用共享环形缓冲区批量提交/收割；
- 混合模式在低负载用中断、高负载切轮询。

这与网络协议栈的「减少陷入次数」思想一致。

## 常见坑

1. 让应用直接写设备寄存器
2. 混淆块设备与字符设备
3. 中断服务里做长任务
4. 忽略驱动的错误处理
5. 认为所有设备都支持随机访问

## 自测题

> [!QUESTION] I/O 系统的分层有什么好处？
> 屏蔽硬件差异、统一接口、集中处理权限与缓冲，提高可移植性。

> [!QUESTION] 设备驱动的主要职责是什么？
> 初始化设备、转换请求、处理中断与错误、管理传输。

> [!QUESTION] 块设备与字符设备的区别是什么？
> 块设备按固定块寻址可随机访问；字符设备按字节流顺序访问。

> [!QUESTION] I/O 控制方式的演进方向是什么？
> 从程序查询到中断再到 DMA，逐步减少 CPU 对数据搬运的参与。
