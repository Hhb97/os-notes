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
 example=('一张复习表', '''```text
机制        解决什么            关键代价
进程调度    多任务共享 CPU      切换开销、公平性
PV 同步     互斥与协作          死锁风险
分页        离散分配大地址空间  页表与 TLB 开销
文件缓存    磁盘慢              一致性与内存占用
```'''),
 advanced=('OS 与组成原理的分工', '''组成原理关心硬件怎么做（Cache、中断、DMA），操作系统关心如何把硬件能力组织成服务。

例如 TLB 由硬件实现，但页表内容与 ASID 由 OS 维护；DMA 由控制器执行，但缓冲区与权限由 OS 管理。两门课的考点经常交叉。''')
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
 example=('一次 read 的路径', '''```text
用户程序 read(fd, buf, n)
  → libc 封装
  → syscall 指令陷入内核
  → 内核检查 fd 权限，调用文件系统
  → 数据从内核缓冲复制到用户 buf
  → 返回用户态，恢复现场
```'''),
 advanced=('系统调用成本优化', '''优化方向：

- vDSO 把部分只读内核数据映射到用户态，避免陷入；
- io_uring 用环形队列批量提交 I/O，减少系统调用次数；
- 用户态驱动（DPDK/SPDK）绕过内核协议栈。

这些本质都是「减少用户态/内核态往返」。''')
)

write(
 'process/process-thread','基础',['进程','线程','PCB','资源分配'],
 '进程与线程的区别、进程控制块 PCB 的内容，以及为什么线程切换比进程切换更轻。',
 '进程与线程',
 ['进程是资源分配的基本单位，线程是CPU调度的基本单位。',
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
 example=('创建线程', '''```c
pthread_t tid;
pthread_create(&tid, NULL, worker, arg);  // 共享进程地址空间
pthread_join(tid, NULL);                 // 等待结束
```

若 worker 修改全局计数器，必须加锁或使用原子操作。'''),
 advanced=('用户级线程与内核级线程', '''用户级线程（ULT）由用户态库调度，内核看不到，切换快但一个阻塞会阻塞整个进程。

内核级线程（KLT）由内核调度，阻塞不影响同进程其他线程，但切换需要陷入内核。

现代实现多为混合模型：多个用户线程映射到若干内核线程。''')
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
      (325,66,125,44,'运行','占用CPU','b3'),(475,66,125,44,'阻塞','等待事件','b5'),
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
 example=('一段状态变化', '''```text
进程 P：
新建 → 就绪 → 运行 → 阻塞（read 磁盘）
                     ↑        ↓
                     └── 就绪 ← 磁盘中断唤醒
→ 运行 → 终止
```'''),
 advanced=('切换成本与调度粒度', '''切换太频繁会浪费 CPU，太稀疏会降低响应性。时间片选择要权衡：

- 时间片小：响应快，但切换开销占比高；
- 时间片大：吞吐好，但交互延迟上升。

这也是 [调度算法](#/scheduling/algorithms) 中 RR 时间片选择的核心问题。''')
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
 example=('典型组合', '''```text
生产者 → 写共享内存 → 写信号量（通知）
消费者 → P 信号量（等待） → 读共享内存

共享内存负责数据搬运，信号量负责同步；两者分工明确。
```'''),
 advanced=('零拷贝通信', '''传统通信经历：用户缓冲 → 内核缓冲 → 用户缓冲，两次拷贝。

优化手段：

- 共享内存：直接映射，零拷贝；
- sendfile/splice：内核内直接转发，减少用户态往返；
- RDMA：网卡直接读写远程内存，绕过内核与 CPU。

选择取决于数据量、延迟要求与同步复杂度。''')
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
 example=('线程池参数', '''```text
CPU 密集：线程数 ≈ CPU 核心数
I/O 密集：线程数 ≈ 核心数 × (1 + 等待时间/计算时间)
队列容量：有界队列，防止任务无限堆积
拒绝策略：超时、丢弃或降级，明确写清
```'''),
 advanced=('上下文切换的真实成本', '''线程切换不止保存寄存器，还可能引发：

- TLB 条目失效；
- Cache 局部性下降；
- 内核态陷入与调度器开销。

因此「线程数 = 核心数」常是 CPU 密集任务的起点，而不是越多越好。''')
)

print('os basics done')
