<div class="hero">
<div class="eyebrow">OS Notes · 操作系统原理</div>
<h1>操作系统，把并发变成秩序</h1>
<p>从进程与调度到同步互斥、内存管理、文件系统与 I/O，系统覆盖核心机制与典型流程。每篇配流程图、公式、PV 例子、易混点与复习提示。</p>
<div class="hero-actions">
<a class="btn btn-primary" href="#/overview/roadmap">从课程地图开始</a>
<a class="btn btn-ghost" href="#/process/process-thread">直接看进程与线程</a>
</div>
</div>

<div id="reviewBox"></div>
<div id="home-stats"></div>

## 学习地图

<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="操作系统学习地图：概念、进程调度、同步内存、文件 I/O、复习">
<a href="#/overview/structure"><rect class="b1" x="20" y="50" width="165" height="48" rx="9"/><text class="ts" x="102" y="74" text-anchor="middle" dominant-baseline="middle">① 概念与结构</text></a>
<a href="#/process/process-thread"><rect class="b2" x="205" y="50" width="165" height="48" rx="9"/><text class="ts" x="287" y="74" text-anchor="middle" dominant-baseline="middle">② 进程与调度</text></a>
<a href="#/sync/critical-section"><rect class="b3" x="390" y="50" width="165" height="48" rx="9"/><text class="ts" x="472" y="74" text-anchor="middle" dominant-baseline="middle">③ 同步与内存</text></a>
<a href="#/file/basics"><rect class="b5" x="575" y="50" width="165" height="48" rx="9"/><text class="ts" x="657" y="74" text-anchor="middle" dominant-baseline="middle">④ 文件与 I/O</text></a>
<line class="l" x1="185" y1="74" x2="205" y2="74" marker-end="url(#arr)"/>
<line class="l" x1="370" y1="74" x2="390" y2="74" marker-end="url(#arr)"/>
<line class="l" x1="555" y1="74" x2="575" y2="74" marker-end="url(#arr)"/>
<text class="ts" x="380" y="26" text-anchor="middle">资源管理与抽象提供，是操作系统的两条主线</text>
<rect class="bg" x="20" y="130" width="720" height="62" rx="10"/>
<text class="th" x="380" y="152" text-anchor="middle" dominant-baseline="middle">横切能力：状态机 · 同步原语 · 地址转换 · 性能计算</text>
<text class="ts" x="380" y="176" text-anchor="middle" dominant-baseline="middle">进程是中心概念，贯穿调度、同步、内存与 I/O</text>
<text class="ts" x="380" y="220" text-anchor="middle">适合课程学习与考研复习</text>
</svg>
<figcaption>图 1：从概念到资源管理的完整路径</figcaption>
</figure>

## 学习路线

| 目标 | 怎么读 |
| --- | --- |
| **建立全局视角** | [课程地图](#/overview/roadmap) → [操作系统结构](#/overview/structure) |
| **理解并发** | [进程与线程](#/process/process-thread) → [状态切换](#/process/state-switch) → [进程通信](#/process/ipc) → [线程模型](#/process/thread-model) |
| **掌握调度** | [调度算法](#/scheduling/algorithms) → [实时与多核](#/scheduling/realtime-multicore) → [指标计算](#/scheduling/metrics) |
| **攻克同步与死锁** | [临界区](#/sync/critical-section) → [信号量与管程](#/sync/semaphore-monitor) → [经典问题](#/sync/classic-problems) → [银行家算法](#/sync/deadlock) |
| **内存管理** | [分区](#/memory/partition) → [分页](#/memory/paging) → [分段](#/memory/segmentation) → [置换与抖动](#/memory/replacement) |
| **文件与 I/O** | [文件系统](#/file/basics) → [文件分配](#/file/allocation) → [磁盘与 RAID](#/file/disk-raid) → [设备驱动](#/io/driver) → [缓冲与 DMA](#/io/buffering) |
| **考前冲刺** | [计算题汇总](#/review/calculation) → [易混概念](#/review/confusion) |

> [!TIP] 学习法
> 每个机制都问：解决什么问题？代价是什么？在最坏情况下会怎样？PV 题先写伪代码再验证。

<div id="home-cats"></div>

## 阅读约定

- **核心要点**：先看结论与边界，再看机制。
- **图表与公式**：调度画甘特图，置换画页框表，银行家画矩阵。
- **例子 / 深化 / 进阶**：例子可照着做，深化讲延伸，进阶讲边界与工程取舍。
- **复习页**：计算题与易混概念集中整理。
- **自测题**：可标记掌握程度，按 1/3/7/14/30 天复习。
- 快捷键：<kbd>Ctrl</kbd> + <kbd>K</kbd> 或 <kbd>/</kbd> 打开搜索。
