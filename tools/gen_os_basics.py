#!/usr/bin/env python3
"""操作系统：课程地图 2 篇 + 进程线程 4 篇。"""
from pagegen import write, fig

# 页内第二张图：手写 SVG（pagegen.fig 只支持单行方块流程图）。
# 注意 <figure> 内部不能有空行，check.py 会校验。
FIG_OS_ROADMAP = '''<figure class="fig">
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
</figure>'''

FIG_SYSCALL = '''<figure class="fig">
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
</figure>'''

FIG_THREAD_SHARE = '''<figure class="fig">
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
</figure>'''

FIG_PROCESS_STATES = '''<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：进程五状态转换图">
<text class="th" x="380" y="34" text-anchor="middle">五状态转换：只有「运行」能直接进入阻塞</text>
<rect class="b1" x="40" y="110" width="110" height="44" rx="9"/>
<text class="tb" x="95" y="132" text-anchor="middle" dominant-baseline="middle">新建</text>
<text class="ts" x="180" y="100" text-anchor="middle">创建</text>
<line class="l" x1="150" y1="132" x2="210" y2="132" marker-end="url(#arr)"/>
<rect class="b2" x="210" y="110" width="110" height="44" rx="9"/>
<text class="tb" x="265" y="132" text-anchor="middle" dominant-baseline="middle">就绪</text>
<text class="ts" x="355" y="112" text-anchor="middle">调度</text>
<line class="la" x1="320" y1="124" x2="390" y2="124" marker-end="url(#arr-a)"/>
<text class="ts" x="355" y="164" text-anchor="middle">时间片到</text>
<line class="l" x1="390" y1="142" x2="320" y2="142" marker-end="url(#arr)"/>
<rect class="b3" x="390" y="110" width="110" height="44" rx="9"/>
<text class="tb" x="445" y="132" text-anchor="middle" dominant-baseline="middle">运行</text>
<text class="ts" x="480" y="182" text-anchor="middle">等 I/O</text>
<line class="l" x1="430" y1="154" x2="400" y2="190" marker-end="url(#arr)"/>
<rect class="b5" x="300" y="190" width="130" height="44" rx="9"/>
<text class="tb" x="365" y="212" text-anchor="middle" dominant-baseline="middle">阻塞</text>
<text class="ts" x="210" y="186" text-anchor="middle">事件到达</text>
<line class="la" x1="300" y1="205" x2="250" y2="154" marker-end="url(#arr-a)"/>
<text class="ts" x="535" y="120" text-anchor="middle">结束</text>
<line class="l" x1="500" y1="132" x2="570" y2="132" marker-end="url(#arr)"/>
<rect class="b1" x="570" y="110" width="110" height="44" rx="9"/>
<text class="tb" x="625" y="132" text-anchor="middle" dominant-baseline="middle">终止</text>
<rect class="bg" x="40" y="222" width="680" height="26" rx="9"/>
<text class="ts" x="380" y="235" text-anchor="middle" dominant-baseline="middle">就绪和阻塞都不占 CPU，区别是就绪「等 CPU」、阻塞「等事件」</text>
</svg>
<figcaption>图 2：阻塞态不能直接回到运行态，必须先经过就绪——这是常考点</figcaption>
</figure>'''

FIG_IPC_COPY = '''<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 2：管道需要两次拷贝，共享内存零拷贝">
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
<figcaption>图 2：选哪种 IPC，本质是在"拷贝开销"和"同步复杂度"之间选</figcaption>
</figure>'''

FIG_THREAD_MODEL = '''<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：多对一、一对一与多对多三种线程映射模型">
<text class="th" x="380" y="34" text-anchor="middle">三种线程模型：ULT 和 KLT 怎么对应</text>
<rect class="bg" x="40" y="56" width="220" height="150" rx="10"/>
<text class="th" x="150" y="76" text-anchor="middle">多对一</text>
<rect class="b2" x="60" y="90" width="180" height="24" rx="6"/>
<text class="ts" x="150" y="102" text-anchor="middle" dominant-baseline="middle">ULT ULT ULT</text>
<line class="la" x1="150" y1="114" x2="150" y2="132" marker-end="url(#arr-a)"/>
<rect class="b3" x="90" y="134" width="120" height="24" rx="6"/>
<text class="ts" x="150" y="146" text-anchor="middle" dominant-baseline="middle">1 个 KLT</text>
<text class="ta" x="150" y="174" text-anchor="middle">一个阻塞全阻塞</text>
<text class="ts" x="150" y="194" text-anchor="middle">用不了多核</text>
<rect class="bg" x="270" y="56" width="220" height="150" rx="10"/>
<text class="th" x="380" y="76" text-anchor="middle">一对一</text>
<rect class="b2" x="290" y="90" width="180" height="24" rx="6"/>
<text class="ts" x="380" y="102" text-anchor="middle" dominant-baseline="middle">ULT ULT ULT</text>
<line class="la" x1="330" y1="114" x2="330" y2="132" marker-end="url(#arr-a)"/>
<line class="la" x1="380" y1="114" x2="380" y2="132" marker-end="url(#arr-a)"/>
<line class="la" x1="430" y1="114" x2="430" y2="132" marker-end="url(#arr-a)"/>
<rect class="b3" x="290" y="134" width="180" height="24" rx="6"/>
<text class="ts" x="380" y="146" text-anchor="middle" dominant-baseline="middle">KLT KLT KLT</text>
<text class="ta" x="380" y="174" text-anchor="middle">阻塞互不影响</text>
<text class="ts" x="380" y="194" text-anchor="middle">创建开销大</text>
<rect class="bg" x="500" y="56" width="220" height="150" rx="10"/>
<text class="th" x="610" y="76" text-anchor="middle">多对多</text>
<rect class="b2" x="520" y="90" width="180" height="24" rx="6"/>
<text class="ts" x="610" y="102" text-anchor="middle" dominant-baseline="middle">ULT × n</text>
<line class="la" x1="610" y1="114" x2="610" y2="132" marker-end="url(#arr-a)"/>
<rect class="b3" x="545" y="134" width="130" height="24" rx="6"/>
<text class="ts" x="610" y="146" text-anchor="middle" dominant-baseline="middle">KLT × m</text>
<text class="ta" x="610" y="174" text-anchor="middle">折中方案</text>
<text class="ts" x="610" y="194" text-anchor="middle">调度复杂</text>
<rect class="bg" x="40" y="216" width="680" height="30" rx="9"/>
<text class="ts" x="380" y="231" text-anchor="middle" dominant-baseline="middle">现代主流是一对一（Linux NPTL、Windows），多对多实现复杂已少见</text>
</svg>
<figcaption>图 2：映射关系决定了"一个线程阻塞会不会拖住别人"</figcaption>
</figure>'''

write(
 'overview/roadmap','基础',['操作系统','学习路线','课程地图','考点'],
 '操作系统学习路线：从进程与调度到同步、内存、文件与 I/O，明确主线与高频考点。',
 '学习路线与课程地图',
 ['操作系统回答两个问题：**如何管理资源**、**如何为程序提供好用的抽象**。',
  '主线是「并发 → 同步 → 内存 → 文件 → I/O」，进程是贯穿全书的中心概念。',
  '考试重点在调度算法、PV 问题、页面置换、死锁与文件分配计算。'],
 [
  ('## 一、三条主线',
   '- **资源管理者**：处理机、内存、设备、文件；\n'
   '- **抽象提供者**：进程、虚拟内存、文件、设备；\n'
   '- **并发支撑者**：调度、同步、通信、死锁处理。'),
  ('## 二、四阶段路线',
   '| 阶段 | 章节 | 核心问题 |\n| --- | --- | --- |\n'
   '| ① 基础 | 概念与结构 | OS 是什么、怎么组织 |\n'
   '| ② 并发 | 进程、调度、同步、死锁 | 多个程序如何共享 CPU |\n'
   '| ③ 资源 | 内存、文件、I/O | 资源如何分配与抽象 |\n'
   '| ④ 复习 | 计算题与易混点 | 公式与题型固化 |\n\n'
   + FIG_OS_ROADMAP + '\n\n'
   '**重心在第二段。** 操作系统的难点几乎都来自"多个执行流同时存在"——同步、死锁、'
   '调度算法这些既难又是考点密集区。第三段的内存和文件相对独立，概念也更直观。\n\n'
   '时间有限时，就按这个优先级分配。'),
  ('## 三、学习方法',
   '- 每个机制都问「解决了什么问题、代价是什么」；\n'
   '- PV 题先写伪代码再验证；\n'
   '- 内存与调度计算必须画表；\n'
   '- 对比类概念用表格整理。'),
 ],
 fig([(25,62,130,44,'① 概念','结构/接口','b1'),(185,62,130,44,'② 并发','进程/调度/PV','b2'),
      (345,62,130,44,'③ 资源','内存/文件/IO','b3'),(505,62,110,44,'④ 复习','公式/易混','b5'),
      (640,62,95,44,'贯穿','进程','b1')],
     [(155,84,185,84,'l'),(315,84,345,84,'l'),(475,84,505,84,'l'),(615,84,640,84,'l')],
     '图 1：四阶段路线，进程概念贯穿始终',
     head='先理解「为什么需要 OS」',foot='并发是主线 · 资源是对象 · 抽象是目标'),
 ('高频考点早知道',
  ['FCFS/SJF/RR 的等待时间与周转时间计算；',
   '生产者消费者、读者写者、哲学家进餐 PV 写法；',
   '银行家算法安全性判断；',
   '分页地址转换与页面置换；',
   '磁盘调度与文件分配。'],
 ('机制比结论重要', '记住「为什么这样设计」，题目变形时仍能推导。')),
 ['只背定义不理解机制', 'PV 题不写伪代码直接猜', '调度计算不画甘特图',
  '把进程与线程混为一谈', '考前才整理易混点'],
 [('操作系统的两条主线是什么？',
   '资源管理与抽象提供；并发能力贯穿其中。'),
  ('推荐学习顺序是什么？',
   '概念结构 → 进程调度 → 同步死锁 → 内存文件 I/O → 复习。'),
  ('高频考点有哪些？',
   '调度算法计算、PV 问题、银行家算法、分页与置换、磁盘调度与文件分配。'),
  ('为什么进程概念贯穿全书？',
   '进程是资源分配与调度的基本单位，内存、文件、设备都围绕进程提供服务。')],
 example=('一张复习表', '''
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
'''),
 advanced=('OS 与组成原理的分工', '''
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
''')
)

write(
 'overview/structure','基础',['操作系统结构','内核','系统调用','中断','用户态内核态'],
 '操作系统的内核结构、系统调用与陷入机制，理解用户态/核心态切换为什么是必要开销。',
 '操作系统概念与结构',
 ['OS 是运行在硬件上的系统软件，为应用提供抽象与资源管理。',
  '用户态通过系统调用陷入核心态；切换伴随上下文保存与权限检查。',
  '宏内核功能集中、性能好；微内核只保留最小机制、稳定性好但通信开销大。'],
 [
  ('## 一、OS 的两种视角',
   '- **向上**：提供进程、文件、设备、虚拟内存等抽象；\n'
   '- **向下**：管理 CPU、内存、磁盘、网卡等资源。'),
  ('## 二、内核结构',
   '| 结构 | 特点 |\n| --- | --- |\n'
   '| 宏内核 | 文件系统、驱动、网络都在内核态，调用快但体积大 |\n'
   '| 微内核 | 仅调度与 IPC 在内核，服务在用户态，可靠但通信多 |\n'
   '| 混合内核 | 折中，现代系统常见 |\n\n'
   + FIG_SYSCALL + '\n\n'
   '宏内核和微内核的差别，落到实处就是**这条虚线要跨几次**：宏内核里文件系统、驱动都在内核态，'
   '一次读文件跨一次边界；微内核里它们是用户态服务进程，同样一次读文件可能要跨好几次（'
   '应用 → 内核 → 文件服务 → 内核 → 应用）。\n\n'
   '这就是微内核"可靠但通信多"的来源——服务崩了不会拖垮内核，代价是边界跨得更频繁。'),
  ('## 三、系统调用',
   '应用调用库函数 → 陷入指令（trap/syscall）→ 保存现场 → 查系统调用号 → 内核服务 → 返回。\n\n'
   '> [!NOTE] 陷入不是函数调用\n> 用户态到核心态需要硬件权限切换，开销远高于普通函数。'),
  ('## 四、中断与异常',
   '- 中断：外部设备异步通知；\n'
   '- 异常：指令执行中的同步事件（缺页、除零）；\n'
   '- 陷入：程序主动请求内核服务。\n\n'
   '三者都会进入内核，但触发原因不同。'),
 ],
 fig([(25,66,125,44,'用户程序','库函数','b1'),(175,66,125,44,'系统调用','陷入指令','b2'),
      (325,66,125,44,'内核态','权限检查','b3'),(475,66,125,44,'服务例程','文件/进程/网络','b5'),
      (625,66,110,44,'返回','恢复现场','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：系统调用的陷入与返回路径',
     head='用户态与核心态的边界是保护机制',foot='宏内核重性能 · 微内核重隔离 · 切换有成本'),
 ('频繁系统调用很贵',
  ['每次陷入都要保存/恢复现场与切换权限。',
   '缓冲批量系统调用能显著降低开销。',
   '用户态网络协议栈（如 DPDK）正是绕过内核开销的思路。'],
 ('异常与中断区别', '异常由当前指令同步产生；中断与当前指令无直接关系。')),
 ['把系统调用当普通函数调用', '混淆中断与异常', '认为微内核一定更好',
  '忽略用户态/内核态切换成本', '把库函数都当系统调用'],
 [('操作系统的两种视角是什么？',
   '向上提供抽象，向下管理资源。'),
  ('系统调用为什么要陷入内核？',
   '用户态无权直接访问受保护资源，必须通过受控入口进入核心态。'),
  ('宏内核与微内核的区别是什么？',
   '宏内核把多数服务放在内核态，性能高但耦合紧；微内核只保留最小机制，服务在用户态，可靠但通信开销大。'),
  ('中断、异常与陷入的区别是什么？',
   '中断来自外部设备且异步；异常由指令同步触发；陷入是程序主动请求内核服务。')],
 example=('一次 read 的路径', '''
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
'''),
 advanced=('系统调用成本优化', '''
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
''')
)

write(
 'process/process-thread','基础',['进程','线程','PCB','资源分配'],
 '进程与线程的区别、进程控制块 PCB 的内容，以及为什么线程切换比进程切换更轻。',
 '进程与线程',
 ['进程是资源分配的基本单位，线程是 CPU 调度的基本单位。',
  '同一进程的线程共享地址空间、文件描述符等资源，但各有独立栈与寄存器上下文。',
  '进程切换要换地址空间；线程切换不换，因此更轻。'],
 [
  ('## 一、进程是什么',
   '进程 = 程序 + 执行状态 + 资源。核心数据结构是 PCB，包含：\n\n'
   '- 进程标识 PID、状态、优先级；\n'
   '- 程序计数器、寄存器上下文；\n'
   '- 内存管理信息（页表）；\n'
   '- 文件描述符与 I/O 状态。'),
  ('## 二、线程是什么',
   '线程是进程内的执行流，拥有：\n\n'
   '- 独立：线程 ID、寄存器、栈、程序计数器；\n'
   '- 共享：代码段、数据段、堆、文件描述符、信号处理。\n\n'
   + FIG_THREAD_SHARE + '\n\n'
   '**每个线程独立的只有栈、寄存器和 PC**——也就是"执行到哪儿"这件事；'
   '其余的代码、全局数据、堆、打开的文件全是共享的。\n\n'
   '> [!NOTE] 共享带来的问题\n'
   '> 线程间传数据不用 IPC，直接读写共享内存就行——但正因为如此，**必须自己加锁**。'
   '进程间默认隔离，通信要走 IPC（慢一些），换来的是一个崩溃不影响另一个。\n'
   '> 这就是"线程快但危险、进程稳但笨重"的根源，两者没有优劣之分。'),
  ('## 三、对比',
   '| 维度 | 进程 | 线程 |\n| --- | --- | --- |\n'
   '| 资源 | 独立地址空间 | 共享进程资源 |\n'
   '| 调度 | 传统上是单位 | 现代是单位 |\n'
   '| 切换成本 | 高（换页表） | 低 |\n'
   '| 崩溃影响 | 隔离 | 可能拖垮整个进程 |'),
  ('## 四、什么时候用多线程',
   '- I/O 密集任务重叠等待；\n'
   '- 多核并行计算；\n'
   '- 需要共享状态的协作任务。\n\n'
   '但线程越多不一定越快，上下文切换与同步开销会抵消收益。'),
 ],
 fig([(25,66,150,46,'进程 A','地址空间/资源','b1'),(205,40,150,40,'线程 1','栈/寄存器','b2'),
      (205,96,150,40,'线程 2','栈/寄存器','b2'),(385,66,150,46,'共享','代码/数据/堆','b3'),
      (565,66,170,46,'调度器','按线程调度','b5')],
     [(175,84,205,60,'l'),(175,90,205,116,'l'),(355,60,385,80,'l'),(355,116,385,92,'l'),(535,89,565,89,'l')],
     '图 1：进程内多线程共享资源但各有执行上下文',
     head='进程管资源，线程管执行',foot='线程切换不换页表 · 共享数据需要同步'),
 ('线程不是越多越好',
  ['CPU 密集线程数超过核心数会频繁切换。',
   '共享数据带来竞态，需要锁与同步设计。',
   '一个线程崩溃可能导致整个进程退出。'],
 ('PCB 与 TCB', '进程控制块 PCB 与线程控制块 TCB 分别保存进程与线程的状态信息。')),
 ['认为线程有独立地址空间', '进程切换只保存 PC', '共享数据不加同步',
  '认为线程数等于加速比', '混淆 PCB 与 TCB'],
 [('进程与线程的区别是什么？',
   '进程是资源分配单位，有独立地址空间；线程是调度单位，共享进程资源但有自己的栈与上下文。'),
  ('PCB 包含什么？',
   'PID、状态、寄存器上下文、内存管理信息、文件描述符与优先级等。'),
  ('为什么线程切换更轻？',
   '同一进程内线程共享地址空间，切换时不需要换页表，只需保存/恢复少量上下文。'),
  ('线程共享与独立的内容各有哪些？',
   '共享代码、数据、堆、文件描述符；独立栈、寄存器、程序计数器与线程 ID。')],
 example=('创建线程', '''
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
'''),
 advanced=('用户级线程与内核级线程', '''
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
''')
)

write(
 'process/state-switch','进阶',['进程状态','上下文切换','阻塞','唤醒'],
 '进程五状态模型、状态转换原因与上下文切换步骤，理解阻塞与唤醒如何驱动调度。',
 '进程状态与上下文切换',
 ['经典五状态：新建、就绪、运行、阻塞、终止。',
  '运行态进程时间片用完回就绪；等待事件进入阻塞；事件发生被唤醒回就绪。',
  '上下文切换要保存当前进程现场并恢复下一个进程现场，是纯开销。'],
 [
  ('## 一、状态转换',
   '| 转换 | 原因 |\n| --- | --- |\n'
   '| 就绪→运行 | 被调度器选中 |\n'
   '| 运行→就绪 | 时间片到 / 更高优先级抢占 |\n'
   '| 运行→阻塞 | 等待 I/O、锁、sleep |\n'
   '| 阻塞→就绪 | 等待事件发生 |\n'
   '| 运行→终止 | 正常结束或异常 |\n\n'
   + FIG_PROCESS_STATES + '\n\n'
   '> [!CAUTION] 阻塞不能直接回到运行\n'
   '> 这是最常考的一条：事件到达后进程进入的是**就绪**态，还要再被调度器选中才能运行。'
   '"阻塞 → 运行"这条边不存在。\n'
   '> 另外注意：就绪和阻塞**都不占 CPU**，区别在于就绪是「等 CPU」（条件已满足），'
   '阻塞是「等事件」（条件还没满足），给它再多 CPU 也跑不了。'),
  ('## 二、切换步骤',
   '1. 保存当前进程 PC、寄存器与状态到 PCB；\n'
   '2. 更新 PCB 状态；\n'
   '3. 选择下一个进程；\n'
   '4. 恢复其 PCB 上下文与页表；\n'
   '5. 跳转到其 PC 继续执行。'),
  ('## 三、何时发生切换',
   '- 时间片耗尽；\n'
   '- 进程阻塞；\n'
   '- 高优先级进程就绪（抢占）；\n'
   '- 中断返回后发现需要重新调度。\n\n'
   '> [!WARNING] 切换不是免费的\n> 保存/恢复上下文、TLB 刷新与缓存失效都会带来开销。'),
  ('## 四、挂起状态',
   '为应对内存不足，OS 可把进程换出到磁盘，形成挂起就绪/挂起阻塞状态。这是虚拟存储与进程管理交叉点。'),
 ],
 fig([(25,66,125,44,'新建','创建','b1'),(175,66,125,44,'就绪','等待调度','b2'),
      (325,66,125,44,'运行','占用 CPU','b3'),(475,66,125,44,'阻塞','等待事件','b5'),
      (625,66,110,44,'终止','回收资源','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(575,88,625,88,'l')],
     '图 1：进程五状态模型主干',
     head='阻塞态是主动让出 CPU，就绪态是等着被调度',foot='切换有成本 · 唤醒不直接上运行态'),
 ('唤醒不等于运行',
  ['阻塞进程被唤醒后先进入就绪队列，等待调度器选中。',
   '唤醒丢失是常见 bug：事件发生在 wait 之前，进程永远阻塞。',
   '条件变量必须配合互斥锁检查条件。'],
 ('上下文与切换', '上下文是「状态快照」，切换是「保存+恢复」的动作。')),
 ['把唤醒当立即运行', '阻塞进程仍占 CPU', '忽略切换开销',
  '时间片到进入阻塞', '混淆挂起与阻塞'],
 [('进程五状态是什么？',
   '新建、就绪、运行、阻塞、终止。'),
  ('运行态进程等待 I/O 时进入什么状态？',
   '阻塞态；I/O 完成后先回就绪态，再由调度器决定是否运行。'),
  ('上下文切换包含哪些主要步骤？',
   '保存当前现场与状态、选择新进程、恢复其上下文与页表并跳转执行。'),
  ('为什么唤醒丢失会发生？',
   '事件发生在进程进入等待之前，之后没人再通知；应在锁内检查条件后再等待。')],
 example=('一段状态变化', '''
一个进程从创建到结束，状态变化序列：

```text
时刻  事件                          状态变化
 0    被 fork 出来                   新建 → 就绪
 3    调度器选中                     就绪 → 运行
 5    调用 read，数据不在页缓存       运行 → 阻塞
12    磁盘数据就绪，中断唤醒          阻塞 → 就绪
13    调度器再次选中                 就绪 → 运行
18    时间片用完                     运行 → 就绪
25    再次被调度                     就绪 → 运行
27    调用 exit                      运行 → 终止
```

这段里有三处值得注意：

**一、阻塞之后不会直接回到运行。** 第 12 时刻数据就绪，进程只是变成就绪，还要等调度器挑中它（第 13 时刻）。这中间的等待就是调度延迟——**在负载高的系统上，它可能比 I/O 本身还长**。

**二、只有「运行」状态在占 CPU。** 这个进程从 0 活到 27，但实际占用 CPU 的只有 `3-5`、`13-18`、`25-27` 共 9 个时刻，CPU 占用率 33%。剩下的时间要么在等 I/O，要么在等调度。

**三、时间片用完是从运行回到就绪，不是阻塞。** 这两者的区别很关键：

```text
就绪 → 调度器随时可以选它
阻塞 → 调度器永远不会选它，直到有事件把它唤醒
```

把阻塞和就绪混为一谈，就解释不了「为什么系统里有几百个进程，负载却不高」——**绝大多数进程都在阻塞态，根本不参与调度**。`ps` 里那一长串进程，真正在就绪队列里排队的通常只有个位数。
'''),
 advanced=('切换成本与调度粒度', '''
「上下文切换」不是一个数，三种切换差一个数量级：

<figure class="fig">
<svg viewBox="0 0 760 272" class="dg" role="img" aria-label="图 3：三种上下文切换的开销阶梯">
<text class="th" x="380" y="28" text-anchor="middle">三种切换，开销差一个数量级</text>
<text class="ts" x="24" y="76" dominant-baseline="middle">同进程内线程</text>
<rect class="b2" x="190" y="62" width="60" height="28" rx="5"/>
<text class="ts" x="262" y="76" dominant-baseline="middle">约 1 微秒，页表不变，TLB 不刷</text>
<text class="ts" x="24" y="112" dominant-baseline="middle">跨进程</text>
<rect class="b3" x="190" y="98" width="180" height="28" rx="5"/>
<text class="ts" x="382" y="112" dominant-baseline="middle">约 3 微秒，要换页表，TLB 部分失效</text>
<text class="ts" x="24" y="148" dominant-baseline="middle">跨核迁移</text>
<rect class="b4" x="190" y="134" width="480" height="28" rx="5"/>
<text class="ts" x="430" y="148" text-anchor="middle" dominant-baseline="middle">约 10 微秒以上，缓存全部要重新预热</text>
<text class="ta" x="380" y="186" text-anchor="middle">前两项是直接成本，第三项大头在缓存失效</text>
<rect class="bg" x="40" y="200" width="680" height="56" rx="9"/>
<text class="ts" x="380" y="218" text-anchor="middle" dominant-baseline="middle">所以调度器会尽量把任务留在原来那个核上，这叫缓存亲和</text>
<text class="ts" x="380" y="240" text-anchor="middle" dominant-baseline="middle">负载均衡和缓存亲和是一对矛盾，调度器要在两者之间权衡</text>
</svg>
<figcaption>图 3：第三行的数字不固定，取决于工作集有多大</figcaption>
</figure>

**跨核迁移的代价为什么不固定？** 因为它等于「把工作集重新搬进新核的 L1/L2」。工作集几 KB 的任务迁移几乎无感，工作集几 MB 的任务迁移一次可能要几十微秒才能恢复到原来的速度——**而这段时间不会出现在任何「上下文切换耗时」的统计里**。

由此引出三条实际做法：

- **绑核。** 对延迟敏感的线程用 `taskset` 或 `sched_setaffinity` 固定在某个核上，彻底避免迁移。代价是失去了负载均衡的灵活性。
- **NUMA 亲和。** 跨 NUMA 节点迁移更糟——不只是缓存失效，连内存访问都要走跨节点的链路，延迟翻倍。所以大内存应用要把线程和它的内存绑在同一个节点。
- **减少切换本身。** 线程数接近核数、用批处理减少阻塞点、用无锁结构减少 park 和 unpark——这些都是在降低切换频率，而不是降低单次开销。

**调度粒度的选择也落在这里**：时间片太小，切换频繁；太大，响应变差。前面调度那一页算过这笔账，而这一页给出了「单次切换到底多贵」的具体数字。
''')
)

write(
 'process/ipc','进阶',['进程通信','管道','消息队列','共享内存','信号'],
 '进程通信方式对比：管道、消息队列、共享内存、信号量与套接字的适用场景与开销。',
 '进程通信',
 ['进程地址空间隔离，通信必须通过内核提供的机制或共享区域。',
  '管道与消息队列由内核中转，简单但涉及拷贝；共享内存最快但要自己同步。',
  '套接字可跨机器，是网络服务的基础抽象。'],
 [
  ('## 一、常见方式',
   '| 方式 | 特点 | 适合 |\n| --- | --- | --- |\n'
   '| 管道 | 字节流、单向、亲缘进程 | 简单流水线 |\n'
   '| 命名管道 | 有路径名，无亲缘也可 | 本机简单通信 |\n'
   '| 消息队列 | 有结构的消息，内核缓冲 | 异步小消息 |\n'
   '| 共享内存 | 映射同一物理页，无内核拷贝 | 大数据量 |\n'
   '| 信号量 | 同步计数 | 配合共享内存 |\n'
   '| 套接字 | 可跨网络 | 通用网络服务 |\n\n'
   + FIG_IPC_COPY + '\n\n'
   '> [!TIP] 最快的不一定最省心\n'
   '> 管道和消息队列都要**两次拷贝**（发送方 → 内核缓冲 → 接收方），内核顺带帮你做了同步；'
   '共享内存是**零拷贝**，两个进程映射同一块物理页，但同步要完全自己做。\n'
   '> 选哪种本质是在「拷贝开销」和「同步复杂度」之间选——数据量小的时候，管道省心得多。'),
  ('## 二、管道细节',
   '管道缓冲区满时写阻塞，空时读阻塞；写端关闭后读返回 EOF。\n\n'
   '经典用法：`producer | consumer`，内核负责缓冲与唤醒。'),
  ('## 三、共享内存',
   '两个进程把同一物理页映射到各自地址空间，写入对方可见。\n\n'
   '必须与信号量或原子操作配合，否则出现竞态。'),
  ('## 四、选择标准',
   '- 数据量：大用共享内存，小用消息；\n'
   '- 关系：无亲缘用命名管道或套接字；\n'
   '- 跨机：只能套接字；\n'
   '- 同步复杂度：消息机制自带阻塞语义，更省心。'),
 ],
 fig([(25,66,125,44,'进程 A','写消息','b1'),(175,66,125,44,'内核缓冲','管道/队列','b2'),
      (325,66,125,44,'进程 B','读消息','b3'),(475,66,125,44,'共享内存','绕过内核','b5'),
      (625,66,110,44,'同步','信号量','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(475,66,625,66,'l')],
     '图 1：内核中转与共享内存两条通信路径',
     head='通信方式的核心差异是「拷贝次数与同步责任」',foot='小消息用队列 · 大数据用共享内存 · 跨机用套接字'),
 ('管道与消息队列',
  ['管道是字节流，没有消息边界；消息队列保留边界。',
   '管道缓冲区有限，写满会阻塞。',
   '多个写者同时写一条管道时，小于 PIPE_BUF 的写入是原子的。'],
 ('共享内存的风险', '一个进程写坏共享数据会直接影响另一个进程，隔离性差。')),
 ['用共享内存却不做同步', '把管道当有消息边界', '无亲缘进程用匿名管道',
  '跨机器通信用消息队列', '认为套接字只能本地通信'],
 [('进程通信为什么需要内核介入？',
   '进程地址空间隔离，默认互相不可见；内核提供受控的共享或中转机制。'),
  ('管道与共享内存的主要区别是什么？',
   '管道由内核缓冲并涉及数据拷贝；共享内存映射同一物理页，无内核拷贝但需自行同步。'),
  ('消息队列与管道的区别是什么？',
   '消息队列保留消息边界并支持按类型接收；管道是字节流。'),
  ('为什么跨机器通信通常用套接字？',
   '套接字封装网络协议栈，支持不同主机上的进程通信。')],
 example=('典型组合', '''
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
'''),
 advanced=('零拷贝通信', '''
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
''')
)

write(
 'process/thread-model','进阶',['线程模型','用户级线程','内核级线程','线程池'],
 '用户级与内核级线程模型、多对一与一对一映射，以及线程池为什么能降低创建销毁开销。',
 '线程模型与实现',
 ['线程可以在用户态管理（ULT），也可以由内核管理（KLT）。',
  'ULT 切换快但一个阻塞会阻塞整个进程；KLT 阻塞独立但切换要陷入内核。',
  '现代系统多用混合模型与线程池，避免频繁创建销毁。'],
 [
  ('## 一、三种映射',
   '| 模型 | 映射 | 优点 | 缺点 |\n| --- | --- | --- | --- |\n'
   '| 多对一 | 多个 ULT → 一个 KLT | 切换快 | 一个阻塞全阻塞 |\n'
   '| 一对一 | 一个 ULT → 一个 KLT | 阻塞独立 | 创建/切换成本高 |\n'
   '| 多对多 | 多个 ULT → 多个 KLT | 折中 | 调度复杂 |\n\n'
   + FIG_THREAD_MODEL + '\n\n'
   '**映射关系决定的核心问题是：一个线程阻塞会不会拖住别人。** 内核的调度单位是 KLT，'
   '多对一模型下内核只看到一个 KLT，任何一个用户线程发起阻塞系统调用，整个进程都停住。\n\n'
   '现代主流是**一对一**（Linux NPTL、Windows）：每个用户线程对应一个内核线程，'
   '阻塞互不影响、能用上多核，代价是创建和切换成本更高。多对多理论上最优，但调度实现过于复杂，'
   '实际系统已很少采用。'),
  ('## 二、ULT 的问题',
   '内核看不到 ULT，因此：\n\n'
   '- 用户线程的阻塞系统调用会阻塞整个进程；\n'
   '- 不能利用多核并行（除非绑定多个 KLT）；\n'
   '- 调度器无法对单个 ULT 做优先级调度。'),
  ('## 三、线程池',
   '预先创建若干工作线程，任务提交到队列由池内线程处理。\n\n'
   '收益：\n\n'
   '- 避免频繁创建/销毁线程；\n'
   '- 限制并发度，防止资源耗尽；\n'
   '- 便于复用与监控。\n\n'
   '> [!NOTE] 池大小怎么定\n> CPU 密集约等于核心数；I/O 密集可更大，但要结合下游容量。'),
  ('## 四、协程',
   '协程是用户态更轻的执行单元，由程序自己调度，切换不涉及内核。\n\n'
   '适合大量 I/O 等待场景，但要求运行时处理阻塞操作，否则会卡住整个线程。'),
 ],
 fig([(25,66,125,44,'ULT 1','用户态调度','b1'),(125,66,125,44,'ULT 2','用户态调度','b1'),
      (275,66,125,44,'运行时','映射/调度','b2'),(425,66,125,44,'KLT 1','内核调度','b3'),
      (575,66,125,44,'KLT 2','内核调度','b3')],
     [(150,88,275,88,'l'),(250,88,425,88,'l'),(425,88,575,88,'l')],
     '图 1：多对多线程模型，用户态运行时把协程映射到内核线程',
     head='线程模型决定「谁负责调度」',foot='ULT 快但阻塞敏感 · KLT 稳但成本高 · 混合最常见'),
 ('协程不是线程',
  ['协程切换由程序控制，通常不涉及内核。',
   '协程栈更小，切换成本更低。',
   '阻塞式 I/O 会拖垮整个线程，需异步运行时支持。'],
 ('线程池不是越多越好', '线程过多会增加切换与内存开销，反而降低吞吐。')),
 ['认为 ULT 可利用多核（一对一才可以）', '线程池无限增大', '协程里调用阻塞 IO',
  '混淆 ULT 与 KLT 的调度者', '一对一模型下忽略创建成本'],
 [('多对一线程模型的问题是什么？',
   '一个用户线程阻塞会导致整个进程阻塞，且无法利用多核。'),
  ('线程池的主要收益是什么？',
   '复用线程、限制并发度、减少创建销毁开销并便于监控。'),
  ('协程为什么更轻？',
   '协程在用户态调度，栈小、切换不涉及内核；但需要运行时避免阻塞。'),
  ('一对一模型的优缺点是什么？',
   '阻塞独立、可利用多核；但线程创建与切换需要内核参与，成本较高。')],
 example=('线程池参数', '''
线程池大小的经典公式：

```text
线程数 = 核数 × (1 + 等待时间 / 计算时间)
```

两种典型负载代进去（8 核机器）：

**CPU 密集型**，每个请求计算 10 ms、等待 0：

```text
线程数 = 8 × (1 + 0/10) = 8
```

再多没用——核就那么多，多出来的线程只会增加切换开销。

**IO 密集型**，每个请求计算 2 ms、等待数据库 18 ms：

```text
线程数 = 8 × (1 + 18/2) = 80
```

因为线程大部分时间在等，CPU 空着，多开线程才能把核喂饱。

**但 80 不是上限，是起点。** 还要用 Little's Law 校验一遍：

```text
目标 QPS 1000，单次 RT 20 ms
并发数 = 1000 × 0.02 = 20
```

**算出来只要 20 个线程**。那 80 是「把 CPU 喂饱需要多少」，20 是「达到目标 QPS 需要多少」——**取两者里较小的那个**，因为超过 20 之后线程只会排队等活干。

第三个约束是下游：数据库连接池只有 30 个，线程开到 80 就会有 50 个在抢连接。**所以最终取 min(80, 20, 30) = 20**。

这也是线程池调优最常见的误区：**只按公式算，不看下游**。线程数调大之后 QPS 没涨、延迟反而升，十次有八次是因为瓶颈在连接池或下游服务，而不在线程数。
'''),
 advanced=('上下文切换的真实成本', '''
线程数超过某个点之后，吞吐不但不涨，还会掉下来：

<figure class="fig">
<svg viewBox="0 0 760 276" class="dg" role="img" aria-label="图 3：线程数增加时吞吐先升后降">
<text class="th" x="380" y="28" text-anchor="middle">线程数和吞吐不是单调关系</text>
<text class="ts" x="24" y="76" dominant-baseline="middle">8 线程</text>
<rect class="b3" x="150" y="62" width="180" height="26" rx="5"/>
<text class="ts" x="342" y="76" dominant-baseline="middle">核没喂饱，吞吐偏低</text>
<text class="ts" x="24" y="112" dominant-baseline="middle">20 线程</text>
<rect class="b2" x="150" y="98" width="480" height="26" rx="5"/>
<text class="ts" x="642" y="112" dominant-baseline="middle">峰值</text>
<text class="ts" x="24" y="148" dominant-baseline="middle">100 线程</text>
<rect class="b3" x="150" y="134" width="430" height="26" rx="5"/>
<text class="ts" x="592" y="148" dominant-baseline="middle">切换开销开始吃掉收益</text>
<text class="ts" x="24" y="184" dominant-baseline="middle">500 线程</text>
<rect class="b4" x="150" y="170" width="250" height="26" rx="5"/>
<text class="ts" x="412" y="184" dominant-baseline="middle">大部分时间在切换，吞吐明显下降</text>
<text class="ta" x="380" y="220" text-anchor="middle">峰值位置由「核数」和「下游能接多少」共同决定</text>
<rect class="bg" x="40" y="234" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="251" text-anchor="middle" dominant-baseline="middle">所以线程池大小要实测找峰值，公式只给一个起点</text>
</svg>
<figcaption>图 3：右半段那条下降的曲线，是很多「加线程反而更慢」的真相</figcaption>
</figure>

曲线右半段下降，有三个叠加的原因：

- **切换开销线性增长。** 500 个线程在 8 个核上轮转，每秒切换次数能到几万，光切换就吃掉可观的 CPU。
- **缓存反复失效。** 每个线程有自己的工作集，500 个线程轮流上核，L1 和 L2 里的数据几乎每次都是冷的——这就是前面说的「跨核迁移的隐性成本」，在高线程数下被放大。
- **锁竞争加剧。** 线程越多，争同一把锁的概率越大。而锁竞争的代价不是线性的——等待队列一长，就会出现大量 park 和 unpark，每次都是一轮上下文切换。

**所以调线程池的正确姿势是实测，不是套公式。** 从公式给的起点出发，上下各试几档，画出吞吐和 P99 延迟两条曲线：

```text
吞吐峰值点   → 这是容量上限
P99 开始陡升的点 → 这通常比吞吐峰值更早，而它才是该取的值
```

两条线分开看，是因为**吞吐峰值处的延迟往往已经很差了**。一个 QPS 最高但 P99 到两秒的配置，没有任何用户会满意——这和前面排队论那一页说的「利用率别超过 70%」是同一回事。
''')
)

print('os basics done')
