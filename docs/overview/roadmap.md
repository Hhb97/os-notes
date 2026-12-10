---
level: 基础
tags: [操作系统, 学习路线, 课程地图, 考点]
summary: 操作系统学习路线：从进程与调度到同步、内存、文件与 I/O，明确主线与高频考点。
---

# 学习路线与课程地图

> [!ABSTRACT] 一句话版本
> - 操作系统回答两个问题：**如何管理资源**、**如何为程序提供好用的抽象**。
> - 主线是「并发 → 同步 → 内存 → 文件 → I/O」，进程是贯穿全书的中心概念。
> - 考试重点在调度算法、PV 问题、页面置换、死锁与文件分配计算。

## 一、三条主线

- **资源管理者**：处理机、内存、设备、文件；
- **抽象提供者**：进程、虚拟内存、文件、设备；
- **并发支撑者**：调度、同步、通信、死锁处理。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：四阶段路线，进程概念贯穿始终">
<text class="ts" x="380" y="24" text-anchor="middle">先理解「为什么需要 OS」</text>
<rect class="b1" x="25" y="62" width="130" height="44" rx="9"/>
<rect class="b2" x="185" y="62" width="130" height="44" rx="9"/>
<rect class="b3" x="345" y="62" width="130" height="44" rx="9"/>
<rect class="b5" x="505" y="62" width="110" height="44" rx="9"/>
<rect class="b1" x="640" y="62" width="95" height="44" rx="9"/>
<line class="l" x1="155" y1="84" x2="185" y2="84" marker-end="url(#arr)"/>
<line class="l" x1="315" y1="84" x2="345" y2="84" marker-end="url(#arr)"/>
<line class="l" x1="475" y1="84" x2="505" y2="84" marker-end="url(#arr)"/>
<line class="l" x1="615" y1="84" x2="640" y2="84" marker-end="url(#arr)"/>
<text class="ts" x="90" y="75" text-anchor="middle" dominant-baseline="middle">① 概念</text>
<text class="ts" x="90" y="94" text-anchor="middle" dominant-baseline="middle">结构/接口</text>
<text class="ts" x="250" y="75" text-anchor="middle" dominant-baseline="middle">② 并发</text>
<text class="ts" x="250" y="94" text-anchor="middle" dominant-baseline="middle">进程/调度/PV</text>
<text class="ts" x="410" y="75" text-anchor="middle" dominant-baseline="middle">③ 资源</text>
<text class="ts" x="410" y="94" text-anchor="middle" dominant-baseline="middle">内存/文件/IO</text>
<text class="ts" x="560" y="75" text-anchor="middle" dominant-baseline="middle">④ 复习</text>
<text class="ts" x="560" y="94" text-anchor="middle" dominant-baseline="middle">公式/易混</text>
<text class="ts" x="687" y="75" text-anchor="middle" dominant-baseline="middle">贯穿</text>
<text class="ts" x="687" y="94" text-anchor="middle" dominant-baseline="middle">进程</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">并发是主线 · 资源是对象 · 抽象是目标</text>
</svg>
<figcaption>图 1：四阶段路线，进程概念贯穿始终</figcaption>
</figure>

## 二、四阶段路线

| 阶段 | 章节 | 核心问题 |
| --- | --- | --- |
| ① 基础 | 概念与结构 | OS 是什么、怎么组织 |
| ② 并发 | 进程、调度、同步、死锁 | 多个程序如何共享 CPU |
| ③ 资源 | 内存、文件、I/O | 资源如何分配与抽象 |
| ④ 复习 | 计算题与易混点 | 公式与题型固化 |

<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 2：操作系统四个学习阶段及其依赖">
<text class="th" x="380" y="34" text-anchor="middle">四个阶段：难度集中在第二段</text>
<rect class="b1" x="30" y="70" width="160" height="50" rx="9"/>
<text class="tb" x="110" y="86" text-anchor="middle" dominant-baseline="middle">① 基础</text>
<text class="ts" x="110" y="106" text-anchor="middle" dominant-baseline="middle">OS 是什么</text>
<line class="l" x1="190" y1="95" x2="210" y2="95" marker-end="url(#arr)"/>
<rect class="b4" x="210" y="70" width="170" height="50" rx="9"/>
<text class="tb" x="295" y="86" text-anchor="middle" dominant-baseline="middle">② 并发</text>
<text class="ts" x="295" y="106" text-anchor="middle" dominant-baseline="middle">进程·调度·同步·死锁</text>
<line class="l" x1="380" y1="95" x2="400" y2="95" marker-end="url(#arr)"/>
<rect class="b3" x="400" y="70" width="160" height="50" rx="9"/>
<text class="tb" x="480" y="86" text-anchor="middle" dominant-baseline="middle">③ 资源</text>
<text class="ts" x="480" y="106" text-anchor="middle" dominant-baseline="middle">内存·文件·I/O</text>
<line class="l" x1="560" y1="95" x2="580" y2="95" marker-end="url(#arr)"/>
<rect class="b5" x="580" y="70" width="150" height="50" rx="9"/>
<text class="tb" x="655" y="86" text-anchor="middle" dominant-baseline="middle">④ 复习</text>
<text class="ts" x="655" y="106" text-anchor="middle" dominant-baseline="middle">计算题与易混点</text>
<text class="ta" x="380" y="152" text-anchor="middle">② 并发是全书的重心：难点和考点几乎都在这一段</text>
<rect class="bg" x="40" y="168" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="186" text-anchor="middle" dominant-baseline="middle">③ 依赖 ②（进程是资源分配的单位），④ 是把前面的题型固化下来</text>
<text class="ts" x="380" y="206" text-anchor="middle" dominant-baseline="middle">时间有限时，优先把同步、死锁、调度算法吃透</text>
</svg>
<figcaption>图 2：时间该花在哪，看这张图比看目录清楚</figcaption>
</figure>

**重心在第二段。** 操作系统的难点几乎都来自"多个执行流同时存在"——同步、死锁、调度算法这些既难又是考点密集区。第三段的内存和文件相对独立，概念也更直观。

时间有限时，就按这个优先级分配。

## 三、学习方法

- 每个机制都问「解决了什么问题、代价是什么」；
- PV 题先写伪代码再验证；
- 内存与调度计算必须画表；
- 对比类概念用表格整理。

## 例子：一张复习表

整门课可以压成六个问题，每一章回答其中一个：

| 章 | 它回答什么 | 一句话答案 |
| --- | --- | --- |
| 进程与线程 | 谁在执行 | 进程是资源单位，线程是调度单位 |
| 调度 | 谁先执行 | 公平、响应、吞吐三者只能取舍 |
| 同步 | 怎么不打架 | 互斥保证正确，顺序保证逻辑 |
| 内存 | 地址怎么来 | 虚拟地址加页表，换来隔离与超配 |
| 文件 | 数据怎么存 | 目录定位、索引寻址、日志保一致 |
| I/O | 外设怎么用 | 分层屏蔽差异，缓冲抹平速度差 |

**六章的依赖关系不是线性的：**

```text
进程与线程 ─→ 调度 ─→ 同步
      │                ↑
      └──→ 内存 ───────┘
              ↓
          文件 ─→ I/O
```

同步要同时用到「进程」和「调度」的概念（阻塞、唤醒都是状态转换），所以它排在两者之后；文件系统大量依赖内存（页缓存就是虚存那一套）。

复习时反过来用这张表：**合上书，对着「它回答什么」那一列自己说答案**，说不出来的那一章就是该重看的。比从第一页顺着看一遍高效得多。

考试里的综合题几乎都跨章：一道「进程读文件」的题会同时考系统调用、页缓存、磁盘调度和阻塞唤醒——**所以最后一轮复习应该按这张依赖图串，而不是按章节**。

## 深化：高频考点早知道

- FCFS/SJF/RR 的等待时间与周转时间计算；
- 生产者消费者、读者写者、哲学家进餐 PV 写法；
- 银行家算法安全性判断；
- 分页地址转换与页面置换；
- 磁盘调度与文件分配。

> [!TIP] 机制比结论重要
> 记住「为什么这样设计」，题目变形时仍能推导。

## 进阶：OS 与组成原理的分工

操作系统的每一项能力，背后都对应一个硬件机制。分不清两者，很多概念就学成了空中楼阁：

<figure class="fig">
<svg viewBox="0 0 760 282" class="dg" role="img" aria-label="图 3：硬件提供机制、操作系统提供策略的四组配对">
<text class="th" x="380" y="28" text-anchor="middle">硬件给机制，操作系统给策略</text>
<rect class="bg" x="30" y="52" width="330" height="150" rx="10"/>
<text class="th" x="195" y="74" text-anchor="middle">硬件提供的机制</text>
<text class="ts" x="195" y="104" text-anchor="middle">中断与异常</text>
<text class="ts" x="195" y="128" text-anchor="middle">特权级与特权指令</text>
<text class="ts" x="195" y="152" text-anchor="middle">MMU 与页表遍历</text>
<text class="ta" x="195" y="180" text-anchor="middle">只提供「能做」</text>
<rect class="bg" x="400" y="52" width="330" height="150" rx="10"/>
<text class="th" x="565" y="74" text-anchor="middle">操作系统给的策略</text>
<text class="ts" x="565" y="104" text-anchor="middle">抢占式调度</text>
<text class="ts" x="565" y="128" text-anchor="middle">进程隔离与权限检查</text>
<text class="ts" x="565" y="152" text-anchor="middle">页面置换与缺页处理</text>
<text class="ta" x="565" y="180" text-anchor="middle">决定「怎么做」</text>
<text class="ta" x="380" y="226" text-anchor="middle">没有时钟中断就没有抢占，没有特权级就没有隔离</text>
<rect class="bg" x="40" y="240" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="257" text-anchor="middle" dominant-baseline="middle">所以「OS 能做什么」的上界，是硬件给定的</text>
</svg>
<figcaption>图 3：每一行左右是配对的，缺了左边，右边无从谈起</figcaption>
</figure>

几个具体的「没有硬件就做不到」：

- **抢占式调度依赖时钟中断。** 没有它，一个死循环的用户程序就能让整台机器失去响应——这正是早期协作式多任务系统的致命伤。
- **进程隔离依赖特权级和 MMU。** 用户态不能执行特权指令、不能访问未映射的地址，这两条都是硬件强制的。OS 只是配置页表，真正拦住非法访问的是 MMU。
- **原子操作依赖硬件指令。** 没有 `cmpxchg` 这类指令，纯软件实现互斥（如 Peterson 算法）既慢又依赖严格的内存序，在现代多核上基本不可用。

反过来也有「硬件给了但 OS 可以不用」的：大页、NUMA 亲和、硬件事务内存——**这些是策略空间，用不用、怎么用，是 OS 和应用的选择**。

考试里分不清时，问一句：**这件事是不是必须改变 CPU 状态才能完成？** 是，那硬件一定参与了；否，那多半是纯软件的策略。

## 常见坑

1. 只背定义不理解机制
2. PV 题不写伪代码直接猜
3. 调度计算不画甘特图
4. 把进程与线程混为一谈
5. 考前才整理易混点

## 自测题

> [!QUESTION] 操作系统的两条主线是什么？
> 资源管理与抽象提供；并发能力贯穿其中。

> [!QUESTION] 推荐学习顺序是什么？
> 概念结构 → 进程调度 → 同步死锁 → 内存文件 I/O → 复习。

> [!QUESTION] 高频考点有哪些？
> 调度算法计算、PV 问题、银行家算法、分页与置换、磁盘调度与文件分配。

> [!QUESTION] 为什么进程概念贯穿全书？
> 进程是资源分配与调度的基本单位，内存、文件、设备都围绕进程提供服务。
