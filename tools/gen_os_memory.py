#!/usr/bin/env python3
"""操作系统：死锁 1 篇 + 内存管理 4 篇 + 文件系统基础 1 篇。"""
from pagegen import write, fig

# 页内第二张图：手写 SVG（pagegen.fig 只支持单行方块流程图）。
# 注意 <figure> 内部不能有空行，check.py 会校验。
FIG_DEADLOCK_GRAPH = '''<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：资源分配图中进程与资源构成的环形等待">
<text class="th" x="380" y="34" text-anchor="middle">资源分配图里的环 = 循环等待</text>
<rect class="b1" x="160" y="70" width="110" height="40" rx="9"/>
<text class="tb" x="215" y="90" text-anchor="middle" dominant-baseline="middle">P1</text>
<text class="ts" x="325" y="82" text-anchor="middle">请求</text>
<line class="la" x1="270" y1="90" x2="380" y2="90" marker-end="url(#arr-a)"/>
<rect class="b3" x="380" y="70" width="110" height="40" rx="9"/>
<text class="tb" x="435" y="90" text-anchor="middle" dominant-baseline="middle">R1</text>
<text class="ts" x="500" y="138" dominant-baseline="middle">已分配</text>
<line class="l" x1="435" y1="110" x2="435" y2="158" marker-end="url(#arr)"/>
<rect class="b1" x="380" y="158" width="110" height="40" rx="9"/>
<text class="tb" x="435" y="178" text-anchor="middle" dominant-baseline="middle">P2</text>
<text class="ts" x="325" y="170" text-anchor="middle">请求</text>
<line class="la" x1="380" y1="178" x2="270" y2="178" marker-end="url(#arr-a)"/>
<rect class="b3" x="160" y="158" width="110" height="40" rx="9"/>
<text class="tb" x="215" y="178" text-anchor="middle" dominant-baseline="middle">R2</text>
<text class="ts" x="110" y="138" dominant-baseline="middle">已分配</text>
<line class="l" x1="215" y1="158" x2="215" y2="110" marker-end="url(#arr)"/>
<rect class="bg" x="40" y="210" width="680" height="28" rx="9"/>
<text class="ts" x="380" y="224" text-anchor="middle" dominant-baseline="middle">每类资源只有一个实例时，有环就是死锁；多实例时环只是必要条件</text>
</svg>
<figcaption>图 2：画出资源分配图，循环等待就从抽象条件变成看得见的环</figcaption>
</figure>'''

FIG_FRAGMENTATION = '''<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 2：内部碎片在已分配块内部，外部碎片在块与块之间">
<text class="th" x="380" y="34" text-anchor="middle">内部碎片在块里面，外部碎片在块之间</text>
<text class="ts" x="40" y="80" dominant-baseline="middle">固定分区</text>
<rect class="b2" x="150" y="62" width="130" height="36" rx="7"/>
<text class="ts" x="215" y="80" text-anchor="middle" dominant-baseline="middle">进程 8KB</text>
<rect class="b4" x="280" y="62" width="50" height="36" rx="7"/>
<text class="ts" x="305" y="80" text-anchor="middle" dominant-baseline="middle">浪费</text>
<text class="ts" x="350" y="80" dominant-baseline="middle">分区 10KB，内部碎片 2KB</text>
<text class="ts" x="40" y="150" dominant-baseline="middle">动态分区</text>
<rect class="b2" x="150" y="132" width="100" height="36" rx="7"/>
<text class="ts" x="200" y="150" text-anchor="middle" dominant-baseline="middle">进程 A</text>
<rect class="b4" x="250" y="132" width="50" height="36" rx="7"/>
<text class="ts" x="275" y="150" text-anchor="middle" dominant-baseline="middle">空 2K</text>
<rect class="b2" x="300" y="132" width="120" height="36" rx="7"/>
<text class="ts" x="360" y="150" text-anchor="middle" dominant-baseline="middle">进程 B</text>
<rect class="b4" x="420" y="132" width="50" height="36" rx="7"/>
<text class="ts" x="445" y="150" text-anchor="middle" dominant-baseline="middle">空 3K</text>
<rect class="b2" x="470" y="132" width="100" height="36" rx="7"/>
<text class="ts" x="520" y="150" text-anchor="middle" dominant-baseline="middle">进程 C</text>
<text class="ts" x="590" y="150" dominant-baseline="middle">共 5K 但不连续</text>
<rect class="bg" x="40" y="186" width="680" height="32" rx="9"/>
<text class="ts" x="380" y="202" text-anchor="middle" dominant-baseline="middle">内部碎片靠减小分区粒度解决，外部碎片靠紧凑或分页解决</text>
</svg>
<figcaption>图 2：分不清时就看位置——在已分配块里面是内部，在块之间是外部</figcaption>
</figure>'''

FIG_MULTILEVEL_PT = '''<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：两级页表的地址划分，以及它为什么比单级省空间">
<text class="th" x="380" y="34" text-anchor="middle">多级页表：为什么能省空间</text>
<rect class="b3" x="100" y="60" width="180" height="34" rx="7"/>
<text class="ts" x="190" y="77" text-anchor="middle" dominant-baseline="middle">一级页号 10 位</text>
<rect class="b2" x="290" y="60" width="180" height="34" rx="7"/>
<text class="ts" x="380" y="77" text-anchor="middle" dominant-baseline="middle">二级页号 10 位</text>
<rect class="b1" x="480" y="60" width="180" height="34" rx="7"/>
<text class="ts" x="570" y="77" text-anchor="middle" dominant-baseline="middle">页内偏移 12 位</text>
<rect class="bg" x="40" y="110" width="330" height="80" rx="10"/>
<text class="th" x="205" y="130" text-anchor="middle">单级页表</text>
<text class="ts" x="205" y="154" text-anchor="middle" dominant-baseline="middle">2^20 项 × 4B = 4 MB</text>
<text class="ta" x="205" y="176" text-anchor="middle" dominant-baseline="middle">必须全部常驻</text>
<rect class="bg" x="390" y="110" width="330" height="80" rx="10"/>
<text class="th" x="555" y="130" text-anchor="middle">两级页表</text>
<text class="ts" x="555" y="154" text-anchor="middle" dominant-baseline="middle">顶级 1 页 + 按需二级页</text>
<text class="ta" x="555" y="176" text-anchor="middle" dominant-baseline="middle">没用到的根本不建</text>
<rect class="bg" x="40" y="200" width="680" height="32" rx="9"/>
<text class="ts" x="380" y="216" text-anchor="middle" dominant-baseline="middle">进程只用几 MB 地址空间时，两级页表可能只要几 KB</text>
</svg>
<figcaption>图 2：省的不是查表时间，是"没用到的那部分压根不建表"</figcaption>
</figure>'''

FIG_PAGE_VS_SEG = '''<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：分页是一维线性地址，分段是二维的段号加偏移">
<text class="th" x="380" y="34" text-anchor="middle">一维 vs 二维：地址空间形态不同</text>
<text class="ts" x="40" y="76" dominant-baseline="middle">分页</text>
<rect class="b2" x="140" y="58" width="560" height="36" rx="7"/>
<text class="ts" x="420" y="76" text-anchor="middle" dominant-baseline="middle">一条连续的线性地址，页的划分对程序员不可见</text>
<text class="ts" x="40" y="140" dominant-baseline="middle">分段</text>
<rect class="b3" x="140" y="122" width="160" height="36" rx="7"/>
<text class="ts" x="220" y="140" text-anchor="middle" dominant-baseline="middle">代码段</text>
<rect class="b3" x="320" y="122" width="160" height="36" rx="7"/>
<text class="ts" x="400" y="140" text-anchor="middle" dominant-baseline="middle">数据段</text>
<rect class="b3" x="500" y="122" width="160" height="36" rx="7"/>
<text class="ts" x="580" y="140" text-anchor="middle" dominant-baseline="middle">栈段</text>
<text class="ts" x="380" y="180" text-anchor="middle">每段独立编号、独立长度，地址是（段号, 段内偏移）</text>
<rect class="bg" x="40" y="194" width="680" height="32" rx="9"/>
<text class="ts" x="380" y="210" text-anchor="middle" dominant-baseline="middle">分段是程序员可见的逻辑划分，所以共享和保护能按模块做</text>
</svg>
<figcaption>图 2：分页为了管内存，分段为了贴合程序结构</figcaption>
</figure>'''

FIG_BELADY = '''<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：FIFO 在页框增加时缺页次数反而上升的 Belady 异常">
<text class="th" x="380" y="34" text-anchor="middle">Belady 异常：FIFO 加页框反而多缺页</text>
<text class="tm" x="380" y="64" text-anchor="middle">访问串 1 2 3 4 1 2 5 1 2 3 4 5</text>
<text class="ts" x="40" y="110" dominant-baseline="middle">3 个页框</text>
<rect class="b3" x="160" y="92" width="200" height="36" rx="7"/>
<text class="tb" x="260" y="110" text-anchor="middle" dominant-baseline="middle">缺页 9 次</text>
<text class="ts" x="40" y="160" dominant-baseline="middle">4 个页框</text>
<rect class="b4" x="160" y="142" width="200" height="36" rx="7"/>
<text class="tb" x="260" y="160" text-anchor="middle" dominant-baseline="middle">缺页 10 次</text>
<text class="ta" x="400" y="160" dominant-baseline="middle">页框更多，缺页更多</text>
<rect class="bg" x="40" y="190" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="208" text-anchor="middle" dominant-baseline="middle">只有 FIFO 会这样，LRU 和 OPT 不会</text>
<text class="ts" x="380" y="228" text-anchor="middle" dominant-baseline="middle">原因是 FIFO 不满足栈性质：页框多时的驻留集不一定包含页框少时的</text>
</svg>
<figcaption>图 2：反直觉，但确实会发生——这也是 FIFO 很少被实际采用的原因</figcaption>
</figure>'''

FIG_PATH_RESOLVE = '''<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：路径解析逐级查目录项得到 inode">
<text class="th" x="380" y="34" text-anchor="middle">路径解析：一级一级查目录项</text>
<text class="tm" x="380" y="64" text-anchor="middle">/home/user/a.txt</text>
<rect class="b1" x="30" y="90" width="160" height="46" rx="9"/>
<text class="tb" x="110" y="106" text-anchor="middle" dominant-baseline="middle">根目录 inode</text>
<text class="ts" x="110" y="126" text-anchor="middle" dominant-baseline="middle">固定已知</text>
<line class="l" x1="190" y1="113" x2="210" y2="113" marker-end="url(#arr)"/>
<rect class="b2" x="210" y="90" width="160" height="46" rx="9"/>
<text class="tb" x="290" y="106" text-anchor="middle" dominant-baseline="middle">查 home</text>
<text class="ts" x="290" y="126" text-anchor="middle" dominant-baseline="middle">得到 inode 号</text>
<line class="l" x1="370" y1="113" x2="390" y2="113" marker-end="url(#arr)"/>
<rect class="b2" x="390" y="90" width="160" height="46" rx="9"/>
<text class="tb" x="470" y="106" text-anchor="middle" dominant-baseline="middle">查 user</text>
<text class="ts" x="470" y="126" text-anchor="middle" dominant-baseline="middle">得到 inode 号</text>
<line class="la" x1="550" y1="113" x2="570" y2="113" marker-end="url(#arr-a)"/>
<rect class="b3" x="570" y="90" width="160" height="46" rx="9"/>
<text class="tb" x="650" y="106" text-anchor="middle" dominant-baseline="middle">查 a.txt</text>
<text class="ts" x="650" y="126" text-anchor="middle" dominant-baseline="middle">得到文件 inode</text>
<text class="ts" x="380" y="166" text-anchor="middle">每一级都要读一次目录文件、再读一次 inode</text>
<rect class="bg" x="40" y="180" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="198" text-anchor="middle" dominant-baseline="middle">所以路径越深，open 的开销越大——这是 dentry 缓存存在的原因</text>
<text class="ts" x="380" y="218" text-anchor="middle" dominant-baseline="middle">inode 里没有文件名：名字在目录项里，这是硬链接能成立的前提</text>
</svg>
<figcaption>图 2：文件名属于目录项，不属于 inode——想通这点，硬链接就不难理解</figcaption>
</figure>'''

write(
 'sync/deadlock','进阶',['死锁','银行家算法','安全序列','资源分配'],
 '死锁四个必要条件、预防/避免/检测/恢复策略，以及银行家算法的安全序列判断。',
 '死锁与银行家算法',
 ['死锁是多个进程互相等待对方持有的资源，谁都无法推进。',
  '四个必要条件：互斥、占有等待、不可剥夺、循环等待；破坏任一即可预防。',
  '银行家算法在分配前检查是否仍存在安全序列，属于死锁避免。'],
 [
  ('## 一、四个必要条件',
   '1. **互斥**：资源一次只能一个进程用；\n'
   '2. **占有并等待**：持有资源同时申请新资源；\n'
   '3. **不可剥夺**：已分配资源不能强行抢走；\n'
   '4. **循环等待**：存在进程—资源的环形链。\n\n'
   + FIG_DEADLOCK_GRAPH + '\n\n'
   '四个条件里最直观的是**循环等待**——画出资源分配图，它就从抽象条件变成一个看得见的环。\n\n'
   '> [!TIP] 记忆法\n'
   '> 「互、占、不、环」四个字，破坏任一条件就不会死锁。\n'
   '> 注意有环不一定死锁：**每类资源只有一个实例时，有环就是死锁**；'
   '若某类资源有多个实例，环只是必要条件，还要看能不能找到安全序列。'),
  ('## 二、四种策略',
   '| 策略 | 思路 | 代价 |\n| --- | --- | --- |\n'
   '| 预防 | 破坏必要条件 | 资源利用率低 |\n'
   '| 避免 | 分配前检查安全性 | 需要预先知道最大需求 |\n'
   '| 检测 | 定期检测死锁 | 检测开销 |\n'
   '| 恢复 | 撤销进程/剥夺资源 | 可能造成损失 |'),
  ('## 三、银行家算法',
   '数据结构：`Available`、`Max`、`Allocation`、`Need = Max - Allocation`。\n\n'
   '请求 `Request_i` 时：\n\n'
   '1. `Request_i ≤ Need_i` 且 `Request_i ≤ Available`；\n'
   '2. 试分配，更新各矩阵；\n'
   '3. 执行安全性算法，存在安全序列则允许，否则回滚。'),
  ('## 四、安全性算法',
   '从 `Work = Available` 开始，反复找 `Need_i ≤ Work` 的进程，分配后 `Work += Allocation_i`，标记完成。\n\n'
   '若所有进程都能完成，则系统安全。'),
 ],
 fig([(25,66,125,44,'请求资源','Request','b1'),(175,66,125,44,'检查上限','≤ Need','b2'),
      (325,66,125,44,'检查可用','≤ Available','b3'),(475,66,125,44,'试分配','更新矩阵','b5'),
      (625,66,110,44,'安全序列','允许/回滚','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：银行家算法的请求检查流程',
     head='银行家只保证「永远不会不安全」',
     foot='Need=Max-Allocation · 安全序列存在才分配'),
 ('银行家的限制',
  ['需要事先声明最大资源需求，现实中常难以准确知道。',
   '只考虑资源数量，不考虑进程优先级与时间约束。',
   '开销随进程与资源类型数量增长。'],
 ('死锁与饥饿不同', '死锁是互相等待无法推进；饥饿是长期得不到资源但系统仍在运行。')),
 ['把安全状态当一定不会死锁（正确但要理解前提）', 'Need 算成 Max+Allocation',
  '试分配失败不回滚', '混淆死锁预防与避免', '忽略请求超过 Need 的情况'],
 [('死锁四个必要条件是什么？',
   '互斥、占有并等待、不可剥夺、循环等待。'),
  ('银行家算法中 Need 如何计算？',
   'Need = Max - Allocation，表示该进程还需要的资源量。'),
  ('安全序列意味着什么？',
   '存在一种进程执行顺序，使每个进程都能获得所需资源并完成。'),
  ('死锁预防与避免的区别是什么？',
   '预防通过破坏必要条件使死锁不可能发生；避免通过分配前检查保持系统安全状态。')],
 example=('安全性检查示例', '''```text
Available = (2,1,0)
P1 Need=(1,0,0) Alloc=(1,0,1)
P2 Need=(0,1,1) Alloc=(0,1,0)

Work=(2,1,0) → P1 可完成 → Work=(3,1,1)
             → P2 可完成 → Work=(3,2,1)
安全序列 <P1,P2>，状态安全。
```'''),
 advanced=('实际系统的选择', '''现代通用操作系统通常不做完整银行家算法，因为最大需求难以预知且开销高。

常见做法：

- 资源有序分配破坏循环等待；
- 超时与重试打破死锁；
- 检测后重启服务或撤销事务；
- 数据库用 wait-for graph 检测死锁。

理解银行家算法的价值在于掌握「安全状态」这一思想。''')
)

write(
 'memory/partition','基础',['内存管理','分区','内部碎片','外部碎片','首次适应'],
 '连续分配管理：单一分区、固定分区与动态分区，内部碎片与外部碎片的成因与区别。',
 '内存管理与分区',
 ['连续分配要求进程占据一整块连续内存，简单但碎片问题突出。',
  '固定分区产生内部碎片；动态分区产生外部碎片。',
  '首次适应、最佳适应与最坏适应是常见的动态分区放置算法。'],
 [
  ('## 一、连续分配方式',
   '| 方式 | 特点 | 碎片 |\n| --- | --- | --- |\n'
   '| 单一连续 | 系统区+用户区 | 浪费大 |\n'
   '| 固定分区 | 预先划分等/不等长区 | 内部碎片 |\n'
   '| 动态分区 | 按进程大小分配 | 外部碎片 |'),
  ('## 二、碎片',
   '**内部碎片**：分配给进程的空间大于实际需要，多出的部分在分区内部浪费。\n\n'
   '**外部碎片**：总空闲空间足够，但不连续，无法容纳新进程。\n\n'
   + FIG_FRAGMENTATION + '\n\n'
   '> [!TIP] 区分技巧\n'
   '> 碎片在「已分配块内部」是内部；在「块之间」是外部。\n'
   '> 两者的解法也不同：**内部碎片靠减小分配粒度**（分区分得更细、页分得更小），'
   '**外部碎片靠紧凑或分页**（把分散的空闲合并，或干脆不要求连续）。'
   '分页之所以能消除外部碎片，正是因为它放弃了"进程必须占一块连续物理内存"这个前提。'),
  ('## 三、放置算法',
   '- **首次适应**：从头找第一个够大的空闲块，快且常用；\n'
   '- **最佳适应**：找最小够大块，保留大块但产生很多小碎片；\n'
   '- **最坏适应**：找最大块，碎片较均匀但很快耗尽大块。'),
  ('## 四、紧凑技术',
   '移动已分配分区，把外部碎片合并成大块。代价是要修改进程地址或依赖动态重定位，且移动期间暂停进程。'),
 ],
 fig([(25,66,140,46,'已分配 100','内部碎片','b1'),(190,66,140,46,'空闲 30','外部碎片','b2'),
      (355,66,140,46,'已分配 80','内部碎片','b3'),(520,66,215,46,'空闲 90','无法容纳大进程','b5')],
     [(165,89,190,89,'l'),(330,89,355,89,'l'),(495,89,520,89,'l')],
     '图 1：内部碎片在块内，外部碎片在块间',
     head='连续分配的宿命是碎片',foot='固定分区→内部 · 动态分区→外部 · 紧凑可合并'),
 ('最佳适应不一定最好',
  ['它保留大块，但会产生大量难以利用的小碎片。',
   '首次适应实际性能常更好，因为局部性更好。'],
 ('分页解决什么', '分页把连续要求打破，从根源上消除外部碎片，但仍有页内碎片。')),
 ['把内部碎片与外部碎片混淆', '认为最佳适应总最优', '紧凑不需要重定位',
  '动态分区产生内部碎片', '固定分区完全没有碎片'],
 [('内部碎片与外部碎片的区别是什么？',
   '内部碎片是分配块内部未使用空间；外部碎片是空闲块分散在已分配块之间。'),
  ('固定分区与动态分区分别产生什么碎片？',
   '固定分区产生内部碎片；动态分区产生外部碎片。'),
  ('首次适应算法的特点是什么？',
   '从空闲链表头开始找第一个足够大的块，速度快、实现简单，实际效果常较好。'),
  ('紧凑技术的作用与代价是什么？',
   '合并外部碎片成大块；代价是移动进程并更新地址或依赖重定位，期间影响运行。')],
 example=('碎片计算', '''```text
内存 100 MB，固定分区每块 16 MB，进程需 10 MB
每块浪费 6 MB → 内部碎片

动态分区：空闲 20+15+10 MB，总 45 MB
进程需 30 MB → 总空间够但没有连续块 → 外部碎片
```'''),
 advanced=('从分区到分页', '''连续分配的碎片问题推动了离散分配：

- 分页：固定大小块，消除外部碎片，但有页内碎片；
- 分段：按逻辑单位分配，便于共享与保护，但有外部碎片；
- 段页式：结合两者优点。

理解碎片是理解后续所有内存管理方案动机的钥匙。''')
)

write(
 'memory/paging','进阶',['分页','页表','地址转换','TLB','有效访存时间'],
 '分页地址转换、页表项结构与 TLB 对有效访存时间的影响，含典型计算题。',
 '分页与地址转换',
 ['分页把进程与内存切成固定大小的页/页框，消除外部碎片。',
  '逻辑地址 = 页号 + 页内偏移；物理地址 = 页框号 + 同一偏移。',
  'TLB 缓存页表项，命中时避免一次额外的内存访问。'],
 [
  ('## 一、地址转换',
   '```text\n逻辑地址 32 位，页大小 4 KB = 2^12 B\n页号 = 高 20 位，偏移 = 低 12 位\n物理地址 = 页框号 × 4KB + 偏移\n```\n\n'
   '页表项包含有效位、页框号、保护位、脏位与访问位。'),
  ('## 二、多级页表',
   '单级页表在 32 位、4 KB 页时需 2^20 项，约 4 MB。多级页表按需分配，节省空间。\n\n'
   '地址划分：一级页号 | 二级页号 | 偏移。\n\n'
   + FIG_MULTILEVEL_PT + '\n\n'
   '**省空间的关键不是"表变小了"，而是"没用到的那部分压根不建表"。** 单级页表必须为'
   '整个 4 GB 地址空间预留 2^20 个表项（约 4 MB），哪怕进程只用了几 MB；'
   '两级页表只需要常驻一个顶级页表，用到哪块才建对应的二级页表。\n\n'
   '> [!NOTE] 多级代价\n'
   '> 每次地址转换要访问多级页表，访存次数变多，所以 **TLB 命中率变得更关键**——'
   '没有 TLB 的话，两级页表意味着每次访存都变成三次。'),
  ('## 三、TLB 与 EMAT',
   '```text\nEMAT = h×(TLB访问 + 访存) + (1-h)×(TLB访问 + 页表访问 + 访存)\n```\n\n'
   'h 是 TLB 命中率。若页表访问也算一次访存，缺失路径要多一次内存访问。'),
  ('## 四、页大小取舍',
   '| 页变大 | 影响 |\n| --- | --- |\n'
   '| 页表变小 | 节省内存 |\n'
   '| TLB 命中率提高 | 覆盖更多地址 |\n'
   '| 页内碎片增大 | 空间浪费 |\n'
   '| 缺页传输变慢 | 一次读更多数据 |'),
 ],
 fig([(25,66,125,44,'逻辑地址','页号+偏移','b1'),(175,66,125,44,'TLB','命中？','b2'),
      (325,66,125,44,'页表','查页框号','b3'),(475,66,125,44,'物理地址','页框+偏移','b5'),
      (625,66,110,44,'Cache','取数据','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：地址转换路径，TLB 命中可跳过内存页表',
     head='分页消除外部碎片，TLB 消除页表延迟',
     foot='EMAT 计算要分清命中与缺失路径'),
 ('页表项标志位',
  ['有效位为 0 表示缺页，触发缺页异常。',
   '脏位决定替换时是否写回磁盘。',
   '访问位用于 LRU 近似算法。'],
 ('TLB 与 Cache 顺序', '先查 TLB 得到物理地址，再用物理地址查 Cache。')),
 ['TLB 缺失当缺页', '页内偏移在转换时改变', 'EMAT 少算一次访存',
  '认为页越大越好', '忽略多级页表的额外访问'],
 [('分页如何消除外部碎片？',
   '内存按固定页框分配，进程最后一页可能有页内碎片，但不存在分散的小空闲块无法利用的问题。'),
  ('逻辑地址与物理地址的页内偏移有什么关系？',
   '偏移相同，转换只替换页号为页框号。'),
  ('TLB 命中与缺页的关系是什么？',
   'TLB 缺失只是页表项不在快表，查内存页表即可；缺页是页面不在物理内存。'),
  ('EMA/EMAT 计算中命中与缺失路径有什么区别？',
   '命中路径为 TLB 查询+访存；缺失路径还要额外访问内存中的页表。')],
 example=('EMAT 计算', '''```text
TLB 命中率 95%，TLB 查询 1 ns，内存访问 100 ns，页表在内存

EMAT = 0.95×(1+100) + 0.05×(1+100+100)
     = 95.95 + 10.05 ≈ 106 ns
```'''),
 advanced=('大页与 NUMA', '''大页（2 MB/1 GB）减少页表项与 TLB 压力，适合数据库、虚拟机等大内存工作集；代价是页内碎片。

NUMA 架构下，CPU 访问本地内存节点更快。操作系统要配合页迁移与内存亲和性调度，否则「本地性」会被破坏。''')
)

write(
 'memory/segmentation','基础',['分段','段页式','共享','保护'],
 '分段管理的基本思想、段表与地址转换，以及段页式结合两者的优势。',
 '分段与段页式',
 ['分段按程序的逻辑单位（代码段、数据段、栈段）划分，便于共享与保护。',
  '分段是二维地址空间：段号 + 段内偏移；段长不固定。',
  '段页式先分段再分页，兼有分段的可共享性与分页的离散分配。'],
 [
  ('## 一、分段地址转换',
   '```text\n逻辑地址 = 段号 s + 段内偏移 d\n物理地址 = 段基址 + d   （需检查 d < 段长）\n```\n\n'
   '段表项含段基址与段长度，越界检查天然支持保护。'),
  ('## 二、分页 vs 分段',
   '| 维度 | 分页 | 分段 |\n| --- | --- | --- |\n'
   '| 划分单位 | 固定大小物理块 | 逻辑模块，长度可变 |\n'
   '| 地址空间 | 一维 | 二维 |\n'
   '| 碎片 | 页内碎片 | 外部碎片 |\n'
   '| 共享保护 | 按页，较粗 | 按段，自然 |\n\n'
   + FIG_PAGE_VS_SEG + '\n\n'
   '表里「一维 vs 二维」这一行最容易背下来却说不清。**分页下地址就是一条连续的数**，'
   '页的边界在哪对程序员完全不可见；**分段下地址是（段号, 段内偏移）两个量**，段的划分正是'
   '程序本身的逻辑结构。\n\n'
   '这决定了保护和共享的粒度：分页只能按固定大小的页来设权限，'
   '而分段天然可以"整个代码段只读、整个数据段可写"，因为段本身就是有意义的单位。'),
  ('## 三、段页式',
   '先把用户程序分段，再把每段分页。逻辑地址 = 段号 + 段内页号 + 页内偏移。\n\n'
   '地址转换：段表 → 该段的页表 → 页框号 → 物理地址。\n\n'
   '> [!TIP] 访问次数\n> 段页式若无快表，一次访存要查段表、页表再访存，共三次内存访问。'),
  ('## 四、应用场景',
   '共享库常以段为单位共享；代码段可读不可写、数据段可写不可执行，都是分段思想的体现。'),
 ],
 fig([(25,66,125,44,'段号','逻辑模块','b1'),(175,66,125,44,'段表','基址+长度','b2'),
      (325,66,125,44,'页表','段内分页','b3'),(475,66,125,44,'物理地址','页框+偏移','b5'),
      (625,66,110,44,'检查','越界/权限','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：段页式的地址转换链路',
     head='分段管语义，分页管物理分配',foot='段页式访问慢，通常靠快表缓存'),
 ('二维地址空间',
  ['分页对用户是一维线性地址；分段需要给出段名与段内偏移。',
   'C 语言的段式内存布局（text/data/stack）是分段思想残留。'],
 ('共享库为何适合分段', '一段代码可被多个进程映射，权限统一，避免按页拆分的复杂性。')),
 ['把分段当分页计算页框号', '段页式不计段表访问', '段内偏移不检查越界',
  '认为分段没有碎片', '混淆段长与页大小'],
 [('分段地址如何转换？',
   '用段号查段表得基址与长度，检查偏移小于段长后相加得到物理地址。'),
  ('分页与分段的主要区别是什么？',
   '分页是固定大小的物理划分，一维地址；分段是逻辑划分，长度可变，二维地址。'),
  ('段页式为什么访问内存次数多？',
   '需要依次查段表、页表，最后访问目标数据；可用快表缓存缓解。'),
  ('分段为什么便于共享与保护？',
   '段对应完整逻辑模块，可整体设置权限并映射给多个进程。')],
 example=('段页式地址划分', '''```text
逻辑地址：| 段号(4) | 段内页号(8) | 页内偏移(12) |

转换：
1. 段号 → 段表项 → 该段页表起始地址
2. 段内页号 → 页表项 → 页框号
3. 页框号 + 偏移 → 物理地址
```'''),
 advanced=('现代系统的段式残留', '''x86 保留段寄存器，但 64 位模式基本使用平坦地址空间，分段作用弱化。权限检查更多依赖页表项（用户/内核、NX 位）。

这说明：分段思想在「共享与语义组织」上仍有价值，但现代实现更多用页级保护加软件约定。''')
)

write(
 'memory/replacement','进阶',['页面置换','LRU','FIFO','Belady','抖动'],
 '页面置换算法与抖动：OPT/FIFO/LRU/Clock 的缺页次数计算，以及工作集模型如何解释抖动。',
 '页面置换与抖动',
 ['缺页且内存满时必须淘汰一页；置换算法影响缺页率与性能。',
  'OPT 理论最优但无法实现；LRU 近似最优但硬件开销大；FIFO 简单但可能出现 Belady 异常。',
  '抖动是频繁换入换出导致系统几乎不执行有效计算。'],
 [
  ('## 一、常见算法',
   '| 算法 | 策略 | 特点 |\n| --- | --- | --- |\n'
   '| OPT | 淘汰未来最晚使用 | 最优，不可实现 |\n'
   '| FIFO | 淘汰最早进入 | 简单，可能 Belady 异常 |\n'
   '| LRU | 淘汰最近最久未用 | 近似最优，实现复杂 |\n'
   '| Clock | 近似 LRU | 使用访问位，开销低 |'),
  ('## 二、Belady 异常',
   'FIFO 中增加页框数反而可能导致缺页次数增加。这是 FIFO 特有的反常现象。\n\n'
   + FIG_BELADY + '\n\n'
   '根本原因是 FIFO **不满足栈性质**：页框数多时的驻留集，不一定包含页框数少时的驻留集。'
   '所以多出来的那个页框可能恰好把"马上要用的页"挤了出去。\n\n'
   'LRU 和 OPT 都满足栈性质（页框越多，驻留的页只增不减），因此不会出现 Belady 异常。'
   '这也是 FIFO 在实际系统里很少被单独使用的原因。'),
  ('## 三、抖动与工作集',
   '**工作集**：进程最近一段时间访问的页面集合。\n\n'
   '若所有进程工作集之和大于物理内存，就会频繁缺页、频繁换出，CPU 利用率反而下降。\n\n'
   '解决：\n\n'
   '- 降低多道程序度；\n'
   '- 工作集模型调度；\n'
   '- 增加内存或优化程序局部性。'),
  ('## 四、计算题步骤',
   '按访问序列逐项模拟，维护内存中页面集合；不在集合中即缺页，按算法选淘汰页，最后统计缺页次数与缺页率。'),
 ],
 fig([(25,66,125,44,'访问序列','页面引用串','b1'),(175,66,125,44,'命中？','在内存？','b2'),
      (325,66,125,44,'缺页','选择淘汰页','b3'),(475,66,125,44,'置换','更新集合','b5'),
      (625,66,110,44,'统计','缺页率','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：页面置换模拟的标准流程',
     head='置换算法影响缺页率，工作集决定抖动',
     foot='FIFO 会 Belady · LRU 近似最优 · 抖动要降多道度'),
 ('LRU 的实现',
  ['精确 LRU 需要链表或计数器，硬件成本高。',
   'Clock 算法用访问位近似，实际系统更常见。',
   '访问位可以由硬件置位，也可以软件模拟。'],
 ('缺页率不等于性能', '每次缺页代价还取决于磁盘速度与是否写回脏页。')),
 ['FIFO 认为页框越多缺页越少', 'LRU 与 OPT 混淆', '工作集理解成进程全部页面',
  '抖动时继续增加多道程序度', '缺页不区分脏页与干净页'],
 [('Belady 异常是什么？',
   'FIFO 置换中增加页框数反而导致缺页次数增加的现象。'),
  ('LRU 与 FIFO 的区别是什么？',
   'LRU 淘汰最近最久未用页面，FIFO 淘汰最早进入页面；LRU 更符合局部性且无 Belady 异常。'),
  ('工作集是什么？',
   '进程在最近一段时间内频繁访问的页面集合。'),
  ('抖动如何缓解？',
   '降低多道程序度、按工作集调度、增加内存或改善程序局部性。')],
 example=('FIFO 模拟', '''```text
访问序列：1 2 3 4 1 2 5 1 2 3 4 5，页框数 3

FIFO 队列变化（略），缺页 9 次
页框数 4 时 FIFO 缺页 10 次 → Belady 异常
LRU 页框数 3 缺页 10 次，页框数 4 缺页 8 次 → 无异常
```'''),
 advanced=('全局置换与局部置换', '''全局置换允许进程抢占其他进程的页框，可能导致被抢占进程抖动；局部置换只在自己的页框内淘汰，隔离性好但资源利用率低。

工作集模型本质上给每个进程设定「应有页框数」，在全局效率与局部公平之间折中。''')
)

write(
 'file/basics','基础',['文件系统','文件','目录','inode','元数据'],
 '文件与文件系统的抽象、文件属性与操作、目录结构与 inode 的作用。',
 '文件系统基础',
 ['文件系统把块设备抽象成「文件」与「目录」，屏蔽底层扇区细节。',
  '文件 = 数据 + 元数据；文件名到数据的映射由目录与索引结构完成。',
  'inode 保存文件元信息与数据块指针，目录本身也是文件。'],
 [
  ('## 一、文件概念',
   '文件是逻辑记录集合，常见操作：创建、打开、读、写、关闭、删除、重命名。\n\n'
   '属性包括：名称、类型、大小、权限、时间戳、所有者、数据块位置。'),
  ('## 二、目录结构',
   '| 结构 | 特点 |\n| --- | --- |\n'
   '| 单级 | 简单，重名困难 |\n'
   '| 二级 | 按用户隔离 |\n'
   '| 树形 | 现代主流，路径清晰 |\n'
   '| 无环图 | 支持硬链接/共享 |\n\n'
   '路径解析：从根目录逐级查目录项，找到目标 inode。\n\n'
   + FIG_PATH_RESOLVE + '\n\n'
   '这个过程有两个值得记住的推论：\n\n'
   '- **路径越深，`open` 的开销越大**，因为每一级都要读目录文件再读 inode。'
   '这正是内核维护 dentry（目录项）缓存的原因；\n'
   '- **inode 里并不存文件名**——名字存在目录项里，inode 只存属性和数据块位置。'
   '想通这一点，硬链接就不难理解了：两个目录项指向同一个 inode，所以它们是完全平等的，'
   '删掉任意一个另一个照样能用。'),
  ('## 三、inode',
   'inode 存：文件类型、权限、大小、时间戳、链接计数、数据块地址。\n\n'
   '目录项把「文件名 → inode 号」关联起来；删除文件通常只是减少链接计数。\n\n'
   '> [!NOTE] 文件名不在 inode 中\n> 同一个 inode 可以有多个名字（硬链接）。'),
  ('## 四、打开文件',
   '系统维护打开文件表：进程级表项指向系统级表项，后者包含文件偏移与 inode 指针。\n\n'
   '多次 open 同一文件可有独立偏移，dup 共享偏移。'),
 ],
 fig([(25,66,125,44,'路径名','/a/b.txt','b1'),(175,66,125,44,'目录项','名字→inode','b2'),
      (325,66,125,44,'inode','元数据+块指针','b3'),(475,66,125,44,'数据块','实际内容','b5'),
      (625,66,110,44,'打开文件表','偏移/状态','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：从路径到数据块的映射链路',
     head='文件系统用名字映射代替地址记忆',foot='目录项管名字 · inode 管元数据 · 打开表管状态'),
 ('硬链接与软链接',
  ['硬链接指向同一 inode，删除原文件后仍可访问。',
   '软链接保存路径字符串，原文件删除后失效。',
   '硬链接不能跨文件系统，软链接可以。'],
 ('删除不等于擦除', 'unlink 只是移除目录项并减少链接计数；数据块可能被复用，恢复工具有机会找回。')),
 ['认为文件名存在 inode 里', '硬链接跨文件系统', '多个 open 共享偏移却未意识到',
  '把目录当普通数据文件却忽略特殊权限', '删除文件就认为数据立即清零'],
 [('文件由哪两部分组成？',
   '数据与元数据；元数据包括权限、大小、时间戳与数据块位置等。'),
  ('inode 的作用是什么？',
   '保存文件元信息与数据块指针；目录项负责把文件名映射到 inode。'),
  ('硬链接与软链接的区别是什么？',
   '硬链接指向同一 inode；软链接保存目标路径，目标删除后失效。'),
  ('为什么多次 open 同一文件可以有独立偏移？',
   '每次 open 创建独立的打开文件表项，指向系统打开文件表与 inode。')],
 example=('路径解析', '''```text
打开 /home/user/note.txt
1. 根目录 inode → 找 home 目录项
2. home inode → 找 user 目录项
3. user inode → 找 note.txt 目录项 → 得到 inode 号
4. 读 inode → 数据块地址 → 读文件
```'''),
 advanced=('日志文件系统', '''直接在磁盘上改元数据，掉电可能导致不一致。日志文件系统先写日志再提交：

- 元数据变更先写入日志区；
- 写完日志再更新实际结构；
- 崩溃后重放或回滚日志。

这用「顺序写」换取一致性，是文件系统可靠性的核心机制。''')
)

print('os memory done')
