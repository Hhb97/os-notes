#!/usr/bin/env python3
"""操作系统：文件分配、磁盘、I/O 与复习 6 篇。"""
from pagegen import write, fig

# 页内第二张图：手写 SVG（pagegen.fig 只支持单行方块流程图）。
# 注意 <figure> 内部不能有空行，check.py 会校验。
FIG_INODE_INDEX = '''<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：混合索引的直接块、一级间接与二级间接各能寻址多大">
<text class="th" x="380" y="34" text-anchor="middle">混合索引：直接 + 一级间接 + 二级间接</text>
<rect class="b1" x="40" y="60" width="150" height="128" rx="9"/>
<text class="tb" x="115" y="124" text-anchor="middle" dominant-baseline="middle">inode</text>
<line class="l" x1="190" y1="78" x2="220" y2="78" marker-end="url(#arr)"/>
<rect class="b2" x="220" y="60" width="230" height="36" rx="7"/>
<text class="ts" x="335" y="78" text-anchor="middle" dominant-baseline="middle">12 个直接块</text>
<text class="tm" x="470" y="78" dominant-baseline="middle">12 × 4KB = 48 KB</text>
<line class="l" x1="190" y1="124" x2="220" y2="124" marker-end="url(#arr)"/>
<rect class="b3" x="220" y="106" width="230" height="36" rx="7"/>
<text class="ts" x="335" y="124" text-anchor="middle" dominant-baseline="middle">1 个一级间接</text>
<text class="tm" x="470" y="124" dominant-baseline="middle">1024 × 4KB = 4 MB</text>
<line class="la" x1="190" y1="170" x2="220" y2="170" marker-end="url(#arr-a)"/>
<rect class="b5" x="220" y="152" width="230" height="36" rx="7"/>
<text class="ts" x="335" y="170" text-anchor="middle" dominant-baseline="middle">1 个二级间接</text>
<text class="tm" x="470" y="170" dominant-baseline="middle">1024² × 4KB = 4 GB</text>
<rect class="bg" x="40" y="200" width="680" height="42" rx="9"/>
<text class="ts" x="380" y="216" text-anchor="middle" dominant-baseline="middle">块 4KB、地址 4B 时，一个块能放 1024 个地址——这是乘数的来源</text>
<text class="ts" x="380" y="234" text-anchor="middle" dominant-baseline="middle">小文件只用直接块，一次寻址就到；大文件才付间接的代价</text>
</svg>
<figcaption>图 2：小文件快、大文件也能撑住——混合索引就是为这两头设计的</figcaption>
</figure>'''

FIG_RAID = '''<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：RAID 0 条带、RAID 1 镜像与 RAID 5 分布校验的数据布局">
<text class="th" x="380" y="34" text-anchor="middle">RAID 0 / 1 / 5 的数据怎么放</text>
<text class="ts" x="40" y="75" dominant-baseline="middle">RAID 0</text>
<rect class="b2" x="140" y="58" width="110" height="34" rx="7"/>
<text class="tm" x="195" y="75" text-anchor="middle" dominant-baseline="middle">A1</text>
<rect class="b2" x="260" y="58" width="110" height="34" rx="7"/>
<text class="tm" x="315" y="75" text-anchor="middle" dominant-baseline="middle">A2</text>
<rect class="b2" x="380" y="58" width="110" height="34" rx="7"/>
<text class="tm" x="435" y="75" text-anchor="middle" dominant-baseline="middle">A3</text>
<text class="ts" x="510" y="75" dominant-baseline="middle">条带，无冗余，坏一块全完</text>
<text class="ts" x="40" y="121" dominant-baseline="middle">RAID 1</text>
<rect class="b3" x="140" y="104" width="110" height="34" rx="7"/>
<text class="tm" x="195" y="121" text-anchor="middle" dominant-baseline="middle">A1</text>
<rect class="b3" x="260" y="104" width="110" height="34" rx="7"/>
<text class="tm" x="315" y="121" text-anchor="middle" dominant-baseline="middle">A1 副本</text>
<text class="ts" x="510" y="121" dominant-baseline="middle">镜像，容量只剩一半</text>
<text class="ts" x="40" y="167" dominant-baseline="middle">RAID 5</text>
<rect class="b5" x="140" y="150" width="110" height="34" rx="7"/>
<text class="tm" x="195" y="167" text-anchor="middle" dominant-baseline="middle">A1</text>
<rect class="b5" x="260" y="150" width="110" height="34" rx="7"/>
<text class="tm" x="315" y="167" text-anchor="middle" dominant-baseline="middle">A2</text>
<rect class="b4" x="380" y="150" width="110" height="34" rx="7"/>
<text class="tm" x="435" y="167" text-anchor="middle" dominant-baseline="middle">P 校验</text>
<text class="ts" x="510" y="167" dominant-baseline="middle">校验分散，坏一块可重建</text>
<rect class="bg" x="40" y="190" width="680" height="42" rx="9"/>
<text class="ts" x="380" y="206" text-anchor="middle" dominant-baseline="middle">RAID 5 写要「读旧数据+读旧校验+写新数据+写新校验」，所以写性能偏低</text>
<text class="ts" x="380" y="224" text-anchor="middle" dominant-baseline="middle">RAID 不是备份：误删会同步到所有盘</text>
</svg>
<figcaption>图 2：RAID 5 的"写惩罚"就来自那一次读改写</figcaption>
</figure>'''

FIG_DEVICE_INDEP = '''<figure class="fig">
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
</figure>'''

FIG_BUFFERING = '''<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 2：单缓冲、双缓冲与循环缓冲在并行度上的差别">
<text class="th" x="380" y="34" text-anchor="middle">单缓冲 / 双缓冲 / 循环缓冲：能不能同时读写</text>
<text class="ts" x="40" y="75" dominant-baseline="middle">单缓冲</text>
<rect class="b4" x="150" y="58" width="200" height="34" rx="7"/>
<text class="ts" x="250" y="75" text-anchor="middle" dominant-baseline="middle">一块缓冲</text>
<text class="ts" x="380" y="75" dominant-baseline="middle">写的时候不能读，串行</text>
<text class="ts" x="40" y="127" dominant-baseline="middle">双缓冲</text>
<rect class="b3" x="150" y="110" width="95" height="34" rx="7"/>
<text class="ts" x="197" y="127" text-anchor="middle" dominant-baseline="middle">缓冲 A</text>
<rect class="b3" x="255" y="110" width="95" height="34" rx="7"/>
<text class="ts" x="302" y="127" text-anchor="middle" dominant-baseline="middle">缓冲 B</text>
<text class="ts" x="380" y="127" dominant-baseline="middle">一个写一个读，可重叠</text>
<text class="ts" x="40" y="179" dominant-baseline="middle">循环缓冲</text>
<rect class="b2" x="150" y="162" width="45" height="34" rx="7"/>
<text class="tm" x="172" y="179" text-anchor="middle" dominant-baseline="middle">1</text>
<rect class="b2" x="200" y="162" width="45" height="34" rx="7"/>
<text class="tm" x="222" y="179" text-anchor="middle" dominant-baseline="middle">2</text>
<rect class="b2" x="250" y="162" width="45" height="34" rx="7"/>
<text class="tm" x="272" y="179" text-anchor="middle" dominant-baseline="middle">3</text>
<rect class="b2" x="300" y="162" width="50" height="34" rx="7"/>
<text class="tm" x="325" y="179" text-anchor="middle" dominant-baseline="middle">…</text>
<text class="ts" x="380" y="179" dominant-baseline="middle">多槽位，适合连续流</text>
<rect class="bg" x="40" y="200" width="680" height="30" rx="9"/>
<text class="ts" x="380" y="215" text-anchor="middle" dominant-baseline="middle">缓冲解决的是速度/粒度不匹配，缓存解决的是重复访问——别混</text>
</svg>
<figcaption>图 2：加缓冲是为了让生产和消费能同时进行，不是为了"存起来"</figcaption>
</figure>'''

FIG_FORMULA_CARD = '''<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：四类计算题各自的核心公式速查">
<text class="th" x="380" y="34" text-anchor="middle">四类计算题，各记一组公式</text>
<rect class="b1" x="40" y="56" width="330" height="80" rx="9"/>
<text class="th" x="205" y="76" text-anchor="middle">调度</text>
<text class="tm" x="205" y="100" text-anchor="middle" dominant-baseline="middle">周转 = 完成 - 到达</text>
<text class="tm" x="205" y="122" text-anchor="middle" dominant-baseline="middle">等待 = 周转 - 服务</text>
<rect class="b2" x="390" y="56" width="330" height="80" rx="9"/>
<text class="th" x="555" y="76" text-anchor="middle">内存</text>
<text class="tm" x="555" y="100" text-anchor="middle" dominant-baseline="middle">页号 = 地址 / 页大小</text>
<text class="tm" x="555" y="122" text-anchor="middle" dominant-baseline="middle">物理址 = 页框×页大小 + 偏移</text>
<rect class="b3" x="40" y="146" width="330" height="80" rx="9"/>
<text class="th" x="205" y="166" text-anchor="middle">文件与磁盘</text>
<text class="tm" x="205" y="190" text-anchor="middle" dominant-baseline="middle">访问 = 寻道+旋转+传输</text>
<text class="tm" x="205" y="212" text-anchor="middle" dominant-baseline="middle">旋转 ≈ (60/转速)/2</text>
<rect class="b5" x="390" y="146" width="330" height="80" rx="9"/>
<text class="th" x="555" y="166" text-anchor="middle">死锁</text>
<text class="tm" x="555" y="190" text-anchor="middle" dominant-baseline="middle">Need = Max - Allocation</text>
<text class="tm" x="555" y="212" text-anchor="middle" dominant-baseline="middle">试分配后找安全序列</text>
<text class="ts" x="380" y="242" text-anchor="middle">拿到题先判断属于哪一类，再套对应公式</text>
</svg>
<figcaption>图 2：公式本身不多，难在"这道题属于哪一类"</figcaption>
</figure>'''

FIG_CONFUSION_AXIS = '''<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：几组易混概念各自比较的维度">
<text class="th" x="380" y="34" text-anchor="middle">易混概念：先确认在比哪个维度</text>
<rect class="b1" x="40" y="60" width="160" height="70" rx="9"/>
<text class="tb" x="120" y="80" text-anchor="middle" dominant-baseline="middle">进程 vs 线程</text>
<text class="ts" x="120" y="102" text-anchor="middle" dominant-baseline="middle">比的是</text>
<text class="ts" x="120" y="118" text-anchor="middle" dominant-baseline="middle">分配 vs 调度单位</text>
<rect class="b2" x="215" y="60" width="160" height="70" rx="9"/>
<text class="tb" x="295" y="80" text-anchor="middle" dominant-baseline="middle">互斥 vs 同步</text>
<text class="ts" x="295" y="102" text-anchor="middle" dominant-baseline="middle">比的是</text>
<text class="ts" x="295" y="118" text-anchor="middle" dominant-baseline="middle">排他 vs 先后</text>
<rect class="b3" x="390" y="60" width="160" height="70" rx="9"/>
<text class="tb" x="470" y="80" text-anchor="middle" dominant-baseline="middle">死锁 vs 饥饿</text>
<text class="ts" x="470" y="102" text-anchor="middle" dominant-baseline="middle">比的是</text>
<text class="ts" x="470" y="118" text-anchor="middle" dominant-baseline="middle">全停 vs 等太久</text>
<rect class="b5" x="565" y="60" width="165" height="70" rx="9"/>
<text class="tb" x="647" y="80" text-anchor="middle" dominant-baseline="middle">缺页 vs 交换</text>
<text class="ts" x="647" y="102" text-anchor="middle" dominant-baseline="middle">比的是</text>
<text class="ts" x="647" y="118" text-anchor="middle" dominant-baseline="middle">单页 vs 整进程</text>
<text class="ta" x="380" y="158" text-anchor="middle">答不上来时，先问「这两个在比什么」，而不是硬背区别</text>
<rect class="bg" x="40" y="174" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="192" text-anchor="middle" dominant-baseline="middle">很多「区别」其实是不同维度的东西，根本不构成对立</text>
<text class="ts" x="380" y="212" text-anchor="middle" dominant-baseline="middle">比如 TLB 和页缓存：一个缓存地址映射，一个缓存文件内容，各管各的</text>
</svg>
<figcaption>图 2：先找到比较的维度，区别自然就出来了</figcaption>
</figure>'''

write(
 'file/allocation','进阶',['文件分配','连续分配','链式分配','索引分配','FAT'],
 '连续、链式与索引三种文件分配方式的空间利用、访问速度与可靠性比较。',
 '目录与文件分配',
 ['文件分配解决「文件的逻辑块放到哪些物理块」的问题。',
  '连续分配快但难扩展且有外部碎片；链式分配省空间但随机访问慢；索引分配折中但需索引块。',
  'FAT 把链表指针集中到文件分配表，兼顾顺序与随机访问。'],
 [
  ('## 一、三种方式',
   '| 方式 | 优点 | 缺点 |\n| --- | --- | --- |\n'
   '| 连续分配 | 顺序/随机访问都快 | 外部碎片，文件难增长 |\n'
   '| 隐式链接 | 无外部碎片，易增长 | 随机访问需遍历 |\n'
   '| 显式链接(FAT) | 链式但指针集中 | FAT 需常驻内存 |\n'
   '| 索引分配 | 支持随机访问 | 索引块开销 |'),
  ('## 二、索引分配细节',
   '每个文件有索引块，存放数据块地址。大文件用多级索引、链接索引或混合索引（直接/间接地址）。\n\n'
   + FIG_INODE_INDEX + '\n\n'
   '> [!TIP] 常考计算\n'
   '> 给定块大小与地址长度，求混合索引支持的最大文件长度。关键是先算**一个块能放多少个地址**：'
   '块 4 KB、地址 4 B 时就是 1024 个，后面所有倍数都从这个数来。\n'
   '> 设计上的巧思在于：小文件只用直接块，一次寻址就能拿到数据；'
   '只有大文件才需要多绕一两跳间接块。'),
  ('## 三、空闲空间管理',
   '- 空闲表/链表；\n'
   '- 位示图：每一位对应一个块，占用小、查找快；\n'
   '- 成组链接：Unix 风格，兼顾效率与可靠性。'),
  ('## 四、选择依据',
   '顺序访问为主可用连续或链式；随机访问多用索引；小文件系统用 FAT 简单可靠。'),
 ],
 fig([(25,66,125,44,'逻辑块号','文件内偏移','b1'),(175,66,125,44,'分配方式','连续/链/索引','b2'),
      (325,66,125,44,'地址映射','物理块号','b3'),(475,66,125,44,'读取','访问磁盘','b5'),
      (625,66,110,44,'缓存','页缓存','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：逻辑块到物理块的映射是文件分配的核心',
     head='分配方式决定「找块成本」',foot='连续快 · 链式省 · 索引折中 · FAT 集中指针'),
 ('FAT 的取舍',
  ['FAT 表常驻内存，随机访问比隐式链接快。',
   '大磁盘 FAT 表本身占用大量内存。',
   'FAT 中的坏块标记是早期可靠性的简单做法。'],
 ('位示图计算', '块数 N 时位示图需要 N/8 字节；常用字长单位换算。')),
 ['认为链式分配支持高效随机访问', '索引分配不需要索引块', '混淆位示图与空闲链表',
  '连续分配适合频繁增长文件', '忽略 FAT 的内存占用'],
 [('连续分配的主要问题是什么？',
   '外部碎片与文件难以动态增长。'),
  ('隐式链接分配为什么随机访问慢？',
   '必须从链头逐块读取指针才能找到目标块。'),
  ('索引分配如何支持大文件？',
   '使用多级索引、链接索引或混合索引（直接+间接地址）。'),
  ('FAT 相比隐式链接的优势是什么？',
   '链接指针集中在 FAT 表中并可常驻内存，随机访问不必逐块读磁盘上的指针。')],
 example=('索引容量计算', '''
经典的多级索引 inode：12 个直接块 + 1 个一级间接 + 1 个二级 + 1 个三级。块大小 4 KB，指针 4 字节，所以**每个索引块能放 1024 个指针**。

```text
直接         12 × 4 KB              =  48 KB
一级间接   1024 × 4 KB              =   4 MB
二级间接   1024² × 4 KB             =   4 GB
三级间接   1024³ × 4 KB             =   4 TB
                                     ────────
最大文件 ≈ 4 TB + 4 GB + 4 MB + 48 KB
```

**更有意思的是访问代价随文件偏移跳变：**

| 访问第 N 块 | 范围 | 额外读索引块 | 总访存 |
| --- | --- | --- | --- |
| N < 12 | 前 48 KB | 0 次 | 1 次 |
| 12 ≤ N < 1036 | 48 KB ~ 4 MB | 1 次 | 2 次 |
| 到 4 GB | — | 2 次 | 3 次 |
| 到 4 TB | — | 3 次 | 4 次 |

**读一个 3 TB 文件末尾的一个块，要先读三个索引块。** 缓存没命中的话就是四次磁盘访问，而读文件开头只要一次。

这个设计的取舍很清楚：**小文件快（绝大多数文件都在 48 KB 以内，一次搞定），大文件慢但能支持**。它赌的是「小文件占绝大多数」，而这个假设在通用文件系统里基本成立。

现代文件系统（ext4、XFS）改用**区段（extent）**：不记每一块的指针，而是记「从第 X 块开始连续 Y 块」。一个连续的 1 GB 文件可能只需要一条记录——**对大文件是数量级的改善，而小文件仍然保留了直接块的快路径**。
'''),
 advanced=('日志结构文件系统', '''
LFS 的想法很激进：**把整个磁盘当成一条只能追加的日志**。

<figure class="fig">
<svg viewBox="0 0 760 276" class="dg" role="img" aria-label="图 3：日志结构文件系统把所有写变成顺序追加，代价是要做垃圾回收">
<text class="th" x="380" y="28" text-anchor="middle">所有写都变成顺序追加</text>
<text class="ts" x="24" y="80" dominant-baseline="middle">传统做法</text>
<rect class="b4" x="110" y="62" width="70" height="36" rx="5"/>
<rect class="b2" x="190" y="62" width="70" height="36" rx="5"/>
<rect class="b4" x="270" y="62" width="70" height="36" rx="5"/>
<rect class="b2" x="350" y="62" width="70" height="36" rx="5"/>
<rect class="b4" x="430" y="62" width="70" height="36" rx="5"/>
<text class="ts" x="560" y="80" dominant-baseline="middle">原地改写，磁头来回跑</text>
<text class="ts" x="24" y="140" dominant-baseline="middle">日志结构</text>
<rect class="b2" x="110" y="122" width="470" height="36" rx="5"/>
<text class="ts" x="345" y="140" text-anchor="middle" dominant-baseline="middle">一路往后追加，永远是顺序写</text>
<text class="ts" x="640" y="140" dominant-baseline="middle">快得多</text>
<text class="ta" x="380" y="186" text-anchor="middle">代价：旧版本的数据块散落各处，要靠垃圾回收腾空间</text>
<rect class="bg" x="40" y="200" width="680" height="62" rx="9"/>
<text class="ts" x="380" y="218" text-anchor="middle" dominant-baseline="middle">回收时要把还有效的块搬到新位置，这又产生写放大</text>
<text class="ts" x="380" y="238" text-anchor="middle" dominant-baseline="middle">磁盘越满，一段里有效块越多，搬得越多，回收越贵</text>
<text class="ts" x="380" y="258" text-anchor="middle" dominant-baseline="middle">所以这类系统都要留出空闲比例，不能用到 95% 以上</text>
</svg>
<figcaption>图 3：顺序写的收益是即时的，垃圾回收的代价是延后的</figcaption>
</figure>

LFS 本身在通用文件系统里没流行起来，但**它的思路被完整继承了下来**，而且继承得非常成功：

- **固态盘的 FTL。** 闪存不能原地改写（要先擦除整块），所以主控层干的就是 LFS 那一套：新数据写到空闲页，旧页标记失效，后台做垃圾回收。**你每天都在用 LFS，只是它藏在固态盘里面。**
- **LSM-Tree 存储引擎。** LevelDB、RocksDB、HBase 全是这个结构：写入先进内存表，满了顺序刷成一个文件，后台做合并（compaction）。合并就是垃圾回收换了个名字。
- **写时复制文件系统。** ZFS、Btrfs 不原地改写，而是写新块再换指针——这也是快照能几乎零成本的原因。

三者有一个共同的代价曲线：**空间利用率越高，回收越贵**。固态盘要留超额配置（over-provisioning），RocksDB 要留磁盘空间给 compaction，ZFS 建议池别超过 80%。

**所以「磁盘还有 5% 空间」在这类系统上不是「还能用一会儿」，而是「性能已经开始崩了」**——这是运维上最容易踩的一脚。
''')
)

write(
 'file/disk-raid','进阶',['磁盘调度','RAID','寻道','可靠性'],
 '磁盘调度算法与 RAID 级别的读写性能、冗余能力与适用场景。',
 '磁盘调度与 RAID',
 ['磁盘调度通过改变请求服务顺序减少寻道时间。',
  'SCAN/C-SCAN 比 FCFS 更均衡；SSTF 可能让远端请求饥饿。',
  'RAID 通过条带化、镜像与校验平衡性能、容量与可靠性。'],
 [
  ('## 一、调度算法',
   '| 算法 | 特点 |\n| --- | --- |\n'
   '| FCFS | 公平但寻道长 |\n'
   '| SSTF | 总寻道少，可能饥饿 |\n'
   '| SCAN | 电梯式双向扫描 |\n'
   '| C-SCAN | 单向循环，等待均匀 |\n'
   '| LOOK/C-LOOK | 只到最远请求，不到磁道端点 |'),
  ('## 二、RAID 级别',
   '| 级别 | 冗余 | 读性能 | 写性能 |\n| --- | --- | --- | --- |\n'
   '| RAID 0 | 无 | 高 | 高 |\n'
   '| RAID 1 | 镜像 | 高 | 中 |\n'
   '| RAID 5 | 分布校验 | 高 | 中（写需读改写） |\n'
   '| RAID 6 | 双校验 | 高 | 较低 |\n'
   '| RAID 10 | 镜像+条带 | 高 | 高 |\n\n'
   + FIG_RAID + '\n\n'
   'RAID 5 的「写性能中等」具体是怎么回事：改一个数据块，要先**读出旧数据**、**读出旧校验**，'
   '算出新校验后再**写数据**、**写校验**——一次逻辑写变成四次物理 I/O，这就是所谓的"写惩罚"。\n\n'
   '> [!CAUTION] RAID 不是备份\n'
   '> 它防的是**磁盘故障**，不防误删除、勒索软件与人为错误——'
   '你删掉的文件会被同步删到所有盘上。RAID 和备份解决的是两个不同的问题。'),
  ('## 三、可靠性指标',
   'MTBF（平均无故障时间）衡量可靠性，MTTR（平均修复时间）衡量可维护性。\n\n'
   '可用性 ≈ MTBF / (MTBF + MTTR)。'),
  ('## 四、SSD 的影响',
   'SSD 没有寻道，传统磁盘调度收益有限；但写放大与磨损均衡成为新的优化对象。'),
 ],
 fig([(25,66,125,44,'请求队列','磁道位置','b1'),(175,66,125,44,'调度','FCFS/SCAN','b2'),
      (325,66,125,44,'磁头移动','寻道时间','b3'),(475,66,125,44,'RAID','条带/校验','b5'),
      (625,66,110,44,'可靠性','MTBF/MTTR','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：磁盘调度与 RAID 两条优化路径',
     head='调度减少等待，RAID 提升性能与冗余',
     foot='SCAN 均衡 · RAID5 写惩罚 · RAID 不替代备份'),
 ('RAID5 写惩罚',
  ['小写需读旧数据、读旧校验、写新数据、写新校验，共四次 IO。',
   '大块顺序写效率更高。',
   '热备盘可缩短降级窗口。'],
 ('可用性计算', 'MTBF 与 MTTR 单位要一致；可用性常用百分比表示。')),
 ['认为 SSTF 最公平', '把 RAID 当备份', '忽略 RAID5 写惩罚',
  'SSD 仍套用寻道调度优化', '可用性公式忘加 MTTR'],
 [('SCAN 与 C-SCAN 的区别是什么？',
   'SCAN 双向扫描，C-SCAN 单向到端点后快速回到起点，等待更均匀。'),
  ('SSTF 的问题是什么？',
   '远端请求可能长期得不到服务，产生饥饿。'),
  ('RAID 5 的特点是什么？',
   '条带化加分布式校验，允许坏一块盘，写操作有读改写惩罚。'),
  ('为什么 RAID 不能替代备份？',
   'RAID 只防磁盘故障，无法防止误删除、勒索软件或站点级灾难。')],
 example=('可用性计算', '''
8 块 4 TB 盘组 RAID 5，坏一块之后重建要多久、能不能重建成功：

```text
重建要读的数据 = 7 × 4 TB = 28 TB
按 100 MB/s 算 = 28e12 ÷ 100e6 = 280000 秒 ≈ 78 小时
```

**三天多的重建窗口，这期间阵列没有任何冗余。** 再坏一块就全丢了。

更麻烦的是不可恢复读错误（URE）。企业级盘的标称 URE 率约为每读 10^14 位出一个：

```text
28 TB = 28e12 字节 × 8 = 2.24e14 位
期望遇到的 URE 数 = 2.24e14 ÷ 1e14 = 2.24 个
```

**期望会碰到两个多读不出来的扇区。** 而 RAID 5 重建时每一块数据都需要，碰到一个就重建失败。

这就是大容量盘时代 RAID 5 被劝退的原因：

| 方案 | 容错 | 重建时碰到 URE |
| --- | --- | --- |
| RAID 5 | 坏 1 块 | **重建失败，数据全丢** |
| RAID 6 | 坏 2 块 | 还有一层冗余，能扛过去 |
| RAID 10 | 每组坏 1 块 | 重建只读镜像盘，读 4 TB 不是 28 TB |

**RAID 10 的重建量只有 RAID 5 的七分之一**，所以重建窗口也短得多（约 11 小时），碰到 URE 的期望值降到 0.32。代价是只有 50% 的空间利用率。

一条经验：**盘越大，越该往 RAID 6 或 RAID 10 走**。4 TB 以上的盘做 RAID 5，等于把整个阵列押在「三天内不出第二个问题」上。
'''),
 advanced=('从 RAID 到分布式存储', '''
重建窗口这个概念，是理解分布式存储为什么长那样的钥匙：

<figure class="fig">
<svg viewBox="0 0 760 272" class="dg" role="img" aria-label="图 3：RAID 重建与分布式存储重建的并行度差别">
<text class="th" x="380" y="28" text-anchor="middle">同样恢复 4 TB，谁来读、谁来写</text>
<rect class="bg" x="30" y="52" width="330" height="140" rx="10"/>
<text class="th" x="195" y="74" text-anchor="middle">RAID 5 重建</text>
<text class="ts" x="195" y="104" text-anchor="middle">读另外 7 块盘的全部数据</text>
<text class="ts" x="195" y="128" text-anchor="middle">全部写到同一块新盘</text>
<text class="ts" x="195" y="152" text-anchor="middle">瓶颈是那一块新盘的写入速度</text>
<text class="ta" x="195" y="178" text-anchor="middle">约 78 小时</text>
<rect class="bg" x="400" y="52" width="330" height="140" rx="10"/>
<text class="th" x="565" y="74" text-anchor="middle">分布式存储重建</text>
<text class="ts" x="565" y="104" text-anchor="middle">丢失的副本分散在几百块盘上</text>
<text class="ts" x="565" y="128" text-anchor="middle">几百块盘同时读，同时写</text>
<text class="ts" x="565" y="152" text-anchor="middle">没有单点瓶颈</text>
<text class="ta" x="565" y="178" text-anchor="middle">几十分钟</text>
<text class="ta" x="380" y="216" text-anchor="middle">重建从几天压到几十分钟，期间再坏一块的概率低几个数量级</text>
<rect class="bg" x="40" y="230" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="247" text-anchor="middle" dominant-baseline="middle">所以分布式存储的可靠性不是靠多存几份，是靠恢复得快</text>
</svg>
<figcaption>图 3：把「一块盘的数据」摊到几百块盘上，重建就能并行</figcaption>
</figure>

**这条推理链值得记住**：数据可靠性取决于「两次故障撞在一起」的概率；这个概率正比于重建窗口的长度；所以**缩短重建窗口比增加冗余度更有效**。

分布式存储的几个设计都从这里来：

- **数据切成小块打散。** 一个 4 TB 的盘上的数据，被切成几万个块分散在几百块盘上。坏一块盘，这几万个块可以在几百块盘上并行重建。
- **副本不放在同一机架。** 机架掉电是相关故障，三副本在同一机架等于只有一副本。
- **纠删码替代多副本。** 10 数据块 + 4 校验块，能容忍坏 4 块，空间开销只有 1.4 倍（三副本是 3 倍）。代价是重建时要读 10 个块来算 1 个，**重建流量更大**——所以它适合冷数据，热数据仍然用多副本。

最后一行又回到了同一个权衡：**纠删码省空间，多副本省重建带宽**。而选哪个，取决于你更怕「存不下」还是更怕「恢复慢」。
''')
)

write(
 'io/driver','基础',['I/O 系统','设备驱动','设备独立性','中断'],
 'I/O 系统的层次结构、设备驱动程序的作用与设备独立性，理解为什么应用不直接操作硬件。',
 'I/O 系统与设备驱动',
 ['I/O 系统分层：用户层 → 设备独立层 → 驱动层 → 中断处理 → 硬件。',
  '驱动把通用系统调用翻译成设备特定命令，屏蔽硬件差异。',
  '设备独立性让应用用同一套接口操作不同设备。'],
 [
  ('## 一、层次结构',
   '```text\n应用程序 → 系统调用 → 设备独立层 → 驱动程序 → 控制器 → 设备\n                     ↑                       ↓\n                   命名/保护              中断处理\n```\n\n'
   '设备独立层提供统一命名、缓冲、错误报告与权限检查。'),
  ('## 二、驱动做什么',
   '- 初始化设备与寄存器；\n'
   '- 把读写请求转成设备命令；\n'
   '- 处理中断与错误；\n'
   '- 管理 DMA 缓冲区与队列。\n\n'
   + FIG_DEVICE_INDEP + '\n\n'
   '**驱动存在的意义，是让上层不必知道硬件差异。** 应用调一个 `read()`，设备独立层按 fd 找到'
   '对应的驱动，剩下的寄存器操作、命令格式、中断处理全由驱动封装。\n\n'
   '这正是 UNIX「一切皆文件」能成立的基础——磁盘、终端、网卡、甚至管道，'
   '在应用眼里都是可以 `read` / `write` 的 fd。'),
  ('## 三、设备分类',
   '| 类型 | 特点 | 例子 |\n| --- | --- | --- |\n'
   '| 块设备 | 按块寻址，可随机访问 | 磁盘 |\n'
   '| 字符设备 | 按字节流访问 | 键盘、串口 |\n'
   '| 网络设备 | 面向报文 | 网卡 |\n\n'
   '> [!NOTE] 统一接口不等于统一行为\n> 不同设备语义差异仍需驱动处理。'),
  ('## 四、I/O 控制方式',
   '程序查询 → 中断驱动 → DMA → 通道/专用处理器。\n\n'
   '演进方向是减少 CPU 对数据搬运的参与。'),
 ],
 fig([(25,66,125,44,'应用','read/write','b1'),(175,66,125,44,'设备独立层','命名/缓冲','b2'),
      (325,66,125,44,'驱动','设备命令','b3'),(475,66,125,44,'中断处理','完成通知','b5'),
      (625,66,110,44,'硬件','控制器/设备','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：I/O 系统的分层与中断回路',
     head='驱动是硬件差异的隔离层',
     foot='块/字符/网络设备语义不同 · 中断负责完成通知'),
 ('驱动在内核态',
  ['驱动 Bug 可能导致内核崩溃，比普通应用危害大。',
   '用户态驱动框架（如 UIO/DPDK）降低内核风险但增加复杂度。',
   '驱动要做严格的输入校验与错误处理。'],
 ('设备文件', 'Unix 把设备抽象为文件，应用用 open/read/ioctl 统一访问。')),
 ['让应用直接写设备寄存器', '混淆块设备与字符设备', '中断服务里做长任务',
  '忽略驱动的错误处理', '认为所有设备都支持随机访问'],
 [('I/O 系统的分层有什么好处？',
   '屏蔽硬件差异、统一接口、集中处理权限与缓冲，提高可移植性。'),
  ('设备驱动的主要职责是什么？',
   '初始化设备、转换请求、处理中断与错误、管理传输。'),
  ('块设备与字符设备的区别是什么？',
   '块设备按固定块寻址可随机访问；字符设备按字节流顺序访问。'),
  ('I/O 控制方式的演进方向是什么？',
   '从程序查询到中断再到 DMA，逐步减少 CPU 对数据搬运的参与。')],
 example=('一次 read 的分层', '''
中断处理为什么要分成上下两半，用网卡收包算一次就清楚了。

**假设全部在中断里处理**：万兆网卡满载时每秒约 80 万个包，每个包的协议栈处理约 2 μs：

```text
中断里要花的时间 = 80 万 × 2 μs = 1.6 秒/秒
```

**超过 100%，而且这期间中断是关着的**——其他设备的中断全部被挡住，系统失去响应。

**分成上下半部之后：**

```text
上半部（关中断）  只做三件事：
    从网卡取走数据、清中断标志、把包挂到队列
    约 0.2 μs × 80 万 = 0.16 秒/秒，占 16%

下半部（开中断）  协议栈处理
    约 1.8 μs × 80 万 = 1.44 秒/秒
    但它在开中断的环境里跑，可以被更紧急的中断打断
    也可以被调度到别的核上
```

**关键不是总时间变少了（并没有），是那 1.44 秒从「关中断」挪到了「开中断」。**

这一条决定了上半部的设计原则：

```text
能挪到下半部的，一律挪走
上半部只做「不做不行」的事：
  - 从设备硬件里取走数据（晚了会被覆盖）
  - 清中断标志（不清会反复触发）
  - 记录一个「有活要干」的标记
```

前面算中断延迟时说「第二段最不可控，而它由你的代码决定」——**上下半部划分就是控制那一段最主要的手段**。
'''),
 advanced=('异步 I/O 与轮询', '''
四种 I/O 模型，区别只在「谁等、等什么」：

<figure class="fig">
<svg viewBox="0 0 760 290" class="dg" role="img" aria-label="图 3：四种 I/O 模型在等待与数据拷贝上的差别">
<text class="th" x="380" y="28" text-anchor="middle">四种模型，区别在谁等、等什么</text>
<rect class="b4" x="40" y="62" width="190" height="38" rx="8"/>
<text class="ts" x="135" y="81" text-anchor="middle" dominant-baseline="middle">阻塞</text>
<text class="ta" x="250" y="86">线程挂起，一个连接占一个线程</text>
<rect class="b3" x="40" y="108" width="190" height="38" rx="8"/>
<text class="ts" x="135" y="127" text-anchor="middle" dominant-baseline="middle">非阻塞轮询</text>
<text class="ta" x="250" y="132">反复问「好了没」，白烧 CPU</text>
<rect class="b2" x="40" y="154" width="190" height="38" rx="8"/>
<text class="ts" x="135" y="173" text-anchor="middle" dominant-baseline="middle">多路复用</text>
<text class="ta" x="250" y="178">一个线程等一批，就绪了再去读</text>
<rect class="b1" x="40" y="200" width="190" height="38" rx="8"/>
<text class="ts" x="135" y="219" text-anchor="middle" dominant-baseline="middle">真异步</text>
<text class="ta" x="250" y="224">连拷贝都交给内核，完成后通知你</text>
<text class="ta" x="380" y="258" text-anchor="middle">前三种在「数据拷贝到用户区」那一步都还是同步的</text>
<rect class="bg" x="40" y="268" width="680" height="18" rx="7"/>
<text class="ts" x="380" y="278" text-anchor="middle" dominant-baseline="middle">只有第四种，从等待到拷贝全程不占用你的线程</text>
</svg>
<figcaption>图 3：多路复用常被叫成「异步」，但它的 read 仍然是同步的</figcaption>
</figure>

**第三行和第四行的区别最常被混淆。** `epoll` 告诉你「这个 fd 可读了」，然后你还要自己调 `read` 把数据从内核拷到用户区——这一步是同步的，会占用你的线程。真异步（`io_uring` 的某些模式、Windows IOCP）是「你提交一个请求，内核把数据放好了再通知你」，拷贝那一步也不占你的线程。

对大多数服务来说这个差别不大，因为拷贝只要几微秒。**但在超高并发下它会变成瓶颈**：十万个连接、每个每秒几次读，光拷贝就能吃掉一个核。

回到轮询那一行，它也不是一无是处：

```text
低延迟场景（高频交易、DPDK 收包）反而会主动选轮询
因为中断本身有几微秒的进出开销，而轮询没有
代价是一个核 100% 空转，专门用来盯着网卡
```

**所以这四种模型没有优劣顺序，只有「每秒事件多少」这个维度**：事件稀疏时阻塞最简单，中等密度时多路复用最划算，极高密度时轮询反而最快——**和前面 I/O 那一章「轮询、中断、DMA 按事件频率选」是完全同一条规律**。
''')
)

write(
 'io/buffering','进阶',['缓冲','高速缓存','DMA','双缓冲','一致性'],
 '缓冲与缓存的区别、单/双缓冲与循环缓冲，以及 DMA 缓冲区的生命周期与一致性问题。',
 '缓冲、高速缓存与 DMA',
 ['缓冲用于平滑速度差异与匹配数据粒度；缓存用于重复利用最近数据。',
  '单缓冲简单但生产消费互相等待；双缓冲与循环缓冲提高并行度。',
  'DMA 缓冲区在传输期间不能被修改或释放，还要考虑缓存一致性。'],
 [
  ('## 一、缓冲 vs 缓存',
   '| 维度 | 缓冲 buffer | 缓存 cache |\n| --- | --- | --- |\n'
   '| 目的 | 平滑速度/粒度差异 | 加速重复访问 |\n'
   '| 数据 | 通常在途中 | 是副本 |\n'
   '| 典型 | 打印缓冲、DMA 缓冲 | 页缓存、磁盘缓存 |'),
  ('## 二、缓冲形式',
   '- **单缓冲**：生产者写入时消费者不能读；\n'
   '- **双缓冲**：一个写、一个读交替；\n'
   '- **循环缓冲**：用头尾指针管理多个槽位，适合连续流。\n\n'
   + FIG_BUFFERING + '\n\n'
   '三种形式的差别就是**生产和消费能不能同时进行**：单缓冲只能串行，双缓冲能一写一读重叠，'
   '循环缓冲用多个槽位进一步吸收速度波动。\n\n'
   '循环缓冲要处理满/空判断，常用「留一个空槽」区分：`head == tail` 为空，'
   '`(tail+1) % n == head` 为满。'),
  ('## 三、DMA 缓冲',
   'DMA 期间：\n\n'
   '1. 缓冲区必须驻留内存，不能换出；\n'
   '2. CPU 不应修改同一区域；\n'
   '3. 传输完成中断后再交给应用。\n\n'
   '> [!CAUTION] 缓存一致性\n> 设备写内存后，CPU Cache 中可能有旧副本；DMA 前后需要必要的缓存无效化/刷新。'),
  ('## 四、页缓存',
   '文件读写先经过页缓存：读命中直接返回；写常先写缓存再异步回写。\n\n'
   '这提升性能，但掉电时可能丢失未写回数据，需要 fsync 语义。'),
 ],
 fig([(25,66,125,44,'生产者','写缓冲','b1'),(175,66,125,44,'缓冲区','单/双/循环','b2'),
      (325,66,125,44,'消费者','读缓冲','b3'),(475,66,125,44,'DMA','设备直写','b5'),
      (625,66,110,44,'一致性','Cache 无效化','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：缓冲在生产者与消费者之间平滑速度差',
     head='缓冲解决速度差，缓存解决重复访问',foot='DMA 缓冲有生命周期与一致性约束'),
 ('fsync 的意义',
  ['write 返回只表示数据进入页缓存。',
   'fsync 强制写回磁盘，保证掉电后数据仍在。',
   '数据库依赖 WAL 与 fsync 保证持久性。'],
 ('零拷贝与缓冲', '减少缓冲次数能降低拷贝开销，但会减少中间处理机会。')),
 ['把 buffer 当 cache 用', 'DMA 期间修改缓冲区', '循环缓冲满空判断错误',
  '认为 write 返回即落盘', '忽略 DMA 与 Cache 一致性'],
 [('缓冲与缓存的区别是什么？',
   '缓冲平滑速度或粒度差异，数据通常在传输途中；缓存保存副本以加速重复访问。'),
  ('双缓冲相比单缓冲的优势是什么？',
   '一个缓冲被写时另一个可被读，减少生产与消费的相互等待。'),
  ('DMA 期间缓冲区为什么不能释放？',
   '设备仍在按物理地址读写；释放或换出会导致数据写到错误位置。'),
  ('为什么需要 fsync？',
   'write 可能只写入页缓存；fsync 强制回写磁盘，保证掉电后数据持久。')],
 example=('循环缓冲判空判满', '''
环形缓冲区的经典难题：`head == tail` 既可能是空，也可能是满。三种解法：

**一、牺牲一个槽位。**

```c
空：head == tail
满：(tail + 1) % N == head
```

最常见，代价是 N 个槽只能装 N-1 个。实现最简单，判断只用两个指针。

**二、加一个计数器。**

```c
空：count == 0
满：count == N
```

不浪费槽位，但多了一个共享变量——**在单生产者单消费者的场景下，这反而是倒退**：原来 head 只被生产者写、tail 只被消费者写，天然无竞争；加了 count 之后两边都要改它，就需要原子操作或锁。

**三、用不取模的绝对序号。**

```c
head 和 tail 一直累加，不取模
空：head == tail
满：tail - head == N
取下标时才 index = pos & (N - 1)      // 要求 N 是 2 的幂
```

既不浪费槽位，也不需要额外同步。代价是容量必须是 2 的幂，以及要处理序号回绕（用无符号整数相减，自然正确）。

**Linux 的 kfifo 用的就是第三种。** 它在单生产者单消费者下完全无锁——这是环形缓冲最有价值的性质：**两端各写各的变量，靠内存屏障保证顺序即可，不需要互斥。**

选哪一种的判据很简单：

```text
多生产者或多消费者  → 反正要加锁，用方案二最清楚
单生产单消费        → 方案三，无锁
图省事、容量不敏感   → 方案一
```
'''),
 advanced=('DMA 与内存屏障', '''
DMA 和 CPU 同时碰同一块内存时，有两个容易被忽略的坑：

<figure class="fig">
<svg viewBox="0 0 760 282" class="dg" role="img" aria-label="图 3：DMA 与 CPU 缓存之间可能出现的两种不一致">
<text class="th" x="380" y="28" text-anchor="middle">DMA 绕过了 CPU，也绕过了它的缓存</text>
<rect class="b4" x="30" y="56" width="330" height="136" rx="10"/>
<text class="th" x="195" y="78" text-anchor="middle">设备写内存，CPU 读到旧值</text>
<text class="ts" x="195" y="106" text-anchor="middle">DMA 把新数据写进内存</text>
<text class="ts" x="195" y="130" text-anchor="middle">但 CPU 缓存里还是旧的那份</text>
<text class="ts" x="195" y="154" text-anchor="middle">读出来是旧数据</text>
<text class="ta" x="195" y="180" text-anchor="middle">要先让缓存失效</text>
<rect class="b4" x="400" y="56" width="330" height="136" rx="10"/>
<text class="th" x="565" y="78" text-anchor="middle">CPU 写内存，设备读到旧值</text>
<text class="ts" x="565" y="106" text-anchor="middle">CPU 写进了自己的缓存</text>
<text class="ts" x="565" y="130" text-anchor="middle">还没刷回内存</text>
<text class="ts" x="565" y="154" text-anchor="middle">DMA 从内存读到的是旧的</text>
<text class="ta" x="565" y="180" text-anchor="middle">要先把缓存刷回去</text>
<text class="ta" x="380" y="216" text-anchor="middle">两个方向各要一次缓存操作，漏一个就是随机的数据错乱</text>
<rect class="bg" x="40" y="230" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="248" text-anchor="middle" dominant-baseline="middle">x86 的缓存一致性协议会自动处理，ARM 等平台要驱动自己做</text>
<text class="ts" x="380" y="268" text-anchor="middle" dominant-baseline="middle">所以同一份驱动代码移植过去，会出现查不出原因的偶发错误</text>
</svg>
<figcaption>图 3：这类 bug 的特征是「概率出现、换台机器就好了」</figcaption>
</figure>

驱动里对应的是两个操作（名字各平台不同，含义一样）：

```text
设备要读内存前   → 把 CPU 缓存刷回内存（flush / clean）
设备写完内存后   → 让 CPU 缓存失效（invalidate）
```

**x86 上硬件自动保证一致性**（DMA 会参与缓存一致性协议），所以在 x86 上写的驱动漏掉这两步也能跑。搬到 ARM 上就会出问题——而且是偶发的、和时序相关的，几乎无法稳定复现。

第二个坑是**编译器和 CPU 的重排序**，这一点和前面同步那一章完全同源：

```c
// 错误：描述符可能还没写完，设备就被启动了
desc->addr = buf;
desc->len  = n;
writel(1, REG_START);      // 可能被重排到前面

// 正确
desc->addr = buf;
desc->len  = n;
wmb();                     // 写屏障，保证上面两行先完成
writel(1, REG_START);
```

**设备看到的顺序和代码里的顺序不是一回事**，这和前面两个线程之间的可见性问题是同一个道理——只不过这次「另一个线程」是一块硬件，而它不会帮你补上屏障。
''')
)

write(
 'review/calculation','进阶',['计算题','公式','操作系统','复习'],
 '操作系统高频计算题汇总：调度指标、页面置换、地址转换、磁盘时间与银行家算法。',
 '操作系统计算题汇总',
 ['计算题靠三件事：画图表、写公式、标单位。',
  '本页汇总调度、内存、文件与死锁四大类公式。',
  '复习时先默写公式，再用典型序列验算。'],
 [
  ('## 一、调度',
   '```text\n周转时间 = 完成时刻 - 到达时刻\n等待时间 = 周转时间 - 服务时间\n带权周转 = 周转 / 服务\n响应比 = (等待 + 服务) / 服务\n```'),
  ('## 二、内存',
   '```text\n页号 = 逻辑地址 / 页大小；偏移 = 逻辑地址 % 页大小\n物理地址 = 页框号×页大小 + 偏移\nEMAT = h×(TLB+访存) + (1-h)×(TLB+页表+访存)\n缺页率 = 缺页次数 / 访问次数\n```'),
  ('## 三、文件与磁盘',
   '```text\n磁盘访问 = 寻道 + 旋转 + 传输\n旋转延迟 ≈ (60/转速)/2\n位示图大小 = 块数 / 8 字节\n索引最大文件 = 地址数 × 块大小\n```'),
  ('## 四、死锁',
   '```text\nNeed = Max - Allocation\nRequest ≤ Need 且 Request ≤ Available\n试分配后存在安全序列 → 状态安全\n```\n\n'
   + FIG_FORMULA_CARD + '\n\n'
   '公式本身都不多，**难点在于判断这道题属于哪一类**。看到"到达时间、服务时间"就是调度；'
   '看到"页大小、逻辑地址"就是内存；看到"转速、磁道"就是磁盘；看到 Max / Allocation 就是死锁。\n\n'
   '判断对了，剩下的只是代数。'),
 ],
 fig([(25,66,125,44,'调度','甘特图','b1'),(175,66,125,44,'内存','页表/置换','b2'),
      (325,66,125,44,'文件','分配/磁盘','b3'),(475,66,125,44,'死锁','银行家','b5'),
      (625,66,110,44,'检查','单位/步骤','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：四大类计算题',
     head='公式是工具，图表是证据',foot='先模拟再统计 · 不要跳步'),
 ('考场策略',
  ['调度题画甘特图，置换题画页框变化表。',
   '地址转换先写出页号与偏移的二进制位划分。',
   '银行家算法每次试分配都要能回滚。'],
 ('错题本', '把因单位或概念混淆做错的题单独标记。')),
 ['把周转当等待', '页号偏移混算', '旋转延迟算整圈',
  '银行家不检查 Request ≤ Need', '缺页率分母用页框数'],
 [('周转时间与等待时间的关系是什么？',
   '等待时间 = 周转时间 - 服务时间。'),
  ('分页地址转换中偏移如何处理？',
   '页内偏移保持不变，只把页号换成页框号。'),
  ('7200 RPM 磁盘平均旋转延迟是多少？',
   '约 4.17 ms，即转半圈的时间。'),
  ('银行家算法中 Need 如何计算？',
   'Need = Max - Allocation。')],
 example=('综合题', '''
一道把调度、内存、I/O 串起来的题：

> 某系统页大小 4 KB、TLB 命中率 95%、TLB 1 ns、访存 100 ns、两级页表、缺页率 0.001、缺页处理 5 ms。某进程执行 1000 万条指令，平均每条访存 1.2 次。求执行时间（忽略 CPU 本身的执行时间）。

**第一步，算一次访存的有效时间：**

```text
TLB 命中        ： 1 + 100            = 101 ns      概率 0.95
TLB 未命中不缺页 ： 1 + 200 + 100      = 301 ns      概率 0.049
缺页            ： 5 ms = 5,000,000 ns             概率 0.001

EMAT = 0.95 × 101 + 0.049 × 301 + 0.001 × 5,000,000
     = 95.95 + 14.75 + 5000
     = 5110.7 ns
```

**第二步，算总时间：**

```text
总访存次数 = 1e7 × 1.2 = 1.2e7 次
总时间     = 1.2e7 × 5110.7 ns ≈ 61.3 秒
```

**第三步，看时间花在哪：**

```text
TLB 命中那部分    95.95 / 5110.7 =  1.9%
页表遍历那部分    14.75 / 5110.7 =  0.3%
缺页那部分        5000  / 5110.7 = 97.8%
```

**千分之一的缺页率吃掉了 98% 的时间。**

把缺页率降到万分之一（比如多给点物理内存）：

```text
EMAT = 0.95×101 + 0.0499×301 + 0.0001×5e6 = 95.95 + 15.02 + 500 = 611 ns
总时间 = 1.2e7 × 611 ns ≈ 7.3 秒        快了 8.4 倍
```

**而如果去优化 TLB 命中率（95% → 99%），EMAT 只从 5110.7 降到 5098，快 0.2%。**

这就是这类综合题真正要考的：**不是会不会套公式，是能不能看出哪一项在主导**。
'''),
 advanced=('从计算到机制', '''
每个公式都该能从机制推出来，推不出来说明只是背下来了：

<figure class="fig">
<svg viewBox="0 0 760 264" class="dg" role="img" aria-label="图 3：常用公式与它们背后机制的对应">
<text class="th" x="380" y="28" text-anchor="middle">公式是机制的记账方式</text>
<rect class="b1" x="40" y="62" width="250" height="36" rx="8"/>
<text class="ts" x="165" y="80" text-anchor="middle" dominant-baseline="middle">有效访存时间 EMAT</text>
<text class="ta" x="310" y="85">三条路径各自的概率乘耗时</text>
<rect class="b2" x="40" y="108" width="250" height="36" rx="8"/>
<text class="ts" x="165" y="126" text-anchor="middle" dominant-baseline="middle">周转时间与等待时间</text>
<text class="ta" x="310" y="131">完成减到达，再减掉真正在跑的那段</text>
<rect class="b3" x="40" y="154" width="250" height="36" rx="8"/>
<text class="ts" x="165" y="172" text-anchor="middle" dominant-baseline="middle">线程数 = 核数乘以某个系数</text>
<text class="ta" x="310" y="177">等待时间占比越高，要越多线程喂饱核</text>
<rect class="b5" x="40" y="200" width="250" height="36" rx="8"/>
<text class="ts" x="165" y="218" text-anchor="middle" dominant-baseline="middle">RMS 利用率上界</text>
<text class="ta" x="310" y="223">最坏周期组合下，低优先级还能挤进去多少</text>
<text class="ta" x="380" y="256" text-anchor="middle">能从右边推出左边，题目怎么变形都不怕</text>
</svg>
<figcaption>图 3：右边那一列是左边的来源，不是对它的注解</figcaption>
</figure>

检验的办法是**改一个条件，看能不能解释结果怎么变**：

```text
如果页表变成四级，EMAT 公式怎么改？
  → 未命中那一项从 1 + 200 + 100 变成 1 + 400 + 100
    因为「遍历页表」这一步的次数就是层级数

如果调度改成抢占式 SJF，等待时间怎么变？
  → 短作业的等待变短，长作业变长，平均值下降
    因为抢占让短作业不必等长作业跑完

如果任务周期全是整数倍，RMS 上界还成立吗？
  → 成立，但很保守，实际可以接近 100%
    因为那个界是按最坏周期组合算的
```

**三个都能答上来，说明公式确实是从机制里长出来的。** 答不上来的那个，回去把对应的那一节重看——比把公式再抄十遍有用得多。

考场上还有一个很实际的用法：**算完先看数量级对不对**。EMAT 算出来 5000 ns，比单次访存 100 ns 大 50 倍，这合理吗？合理——因为有千分之一的缺页，而缺页是 5 毫秒。能做这一步自检，就能挡住大部分低级计算错误。
''')
)

write(
 'review/confusion','基础',['易混概念','对比','复习'],
 '操作系统易混概念对比：进程/线程、互斥/同步、死锁/饥饿、分页/分段、缓冲/缓存等。',
 '易混概念对比',
 ['易混点不是定义不会，而是场景一变就分不清。',
  '每组概念用「判断标准 + 典型例子」记忆。',
  '本页集中整理最容易丢分的几组概念。'],
 [
  ('## 一、并发类',
   '| 对比 | 判断标准 |\n| --- | --- |\n'
   '| 进程 vs 线程 | 资源分配单位 vs 调度单位 |\n'
   '| 互斥 vs 同步 | 防止同时进入 vs 控制先后顺序 |\n'
   '| 死锁 vs 饥饿 | 谁都无法推进 vs 长期得不到服务 |\n'
   '| 抢占 vs 非抢占 | 能否中途剥夺 CPU |\n\n'
   + FIG_CONFUSION_AXIS + '\n\n'
   '**记忆这些对比的关键，是先确认「在比哪个维度」。** 进程和线程比的是"资源分配单位 vs 调度单位"，'
   '互斥和同步比的是"排他 vs 先后"——维度找对了，区别自然就出来了，不需要硬背。\n\n'
   '而且很多所谓的"区别"其实是**不同维度的东西**，根本不构成对立。'
   '比如 TLB 和页缓存：一个缓存地址映射、一个缓存文件内容，各管各的，没有可比性。'),
  ('## 二、内存类',
   '| 对比 | 判断标准 |\n| --- | --- |\n'
   '| 内部碎片 vs 外部碎片 | 块内浪费 vs 块间浪费 |\n'
   '| 分页 vs 分段 | 固定大小 vs 逻辑单位 |\n'
   '| TLB vs 页缓存 | 缓存地址映射 vs 缓存文件内容 |\n'
   '| 缺页 vs 交换 | 单页按需调入 vs 整进程换出 |'),
  ('## 三、文件与 I/O',
   '| 对比 | 判断标准 |\n| --- | --- |\n'
   '| 缓冲 vs 缓存 | 平滑速度差 vs 复用最近数据 |\n'
   '| 硬链接 vs 软链接 | 同一 inode vs 保存路径 |\n'
   '| 中断 vs DMA | 处理事件 vs 搬运数据 |\n'
   '| write vs fsync | 进入缓存 vs 落盘 |'),
  ('## 四、复习建议',
   '- 每组写一句「什么时候用哪个」；\n'
   '- 用一道题验证判断标准；\n'
   '- 考前只看这张表，不再通读教材。'),
 ],
 fig([(25,66,125,44,'并发','进程/同步/死锁','b1'),(175,66,125,44,'内存','碎片/分页','b2'),
      (325,66,125,44,'文件','链接/缓存','b3'),(475,66,125,44,'I/O','中断/DMA','b5'),
      (625,66,110,44,'复习','判断标准','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：易混概念的四个板块',
     head='对比记忆比孤立记忆牢靠',foot='每组都要有判断标准和例子'),
 ('主动回忆',
  ['合上书自问「死锁和饥饿有什么区别」，能说清才算掌握。',
   '把错题对应的易混组标出来，优先复习。'],
 ('不要只背定义', '能说清区别还不够，要能在题目情境中选择。')),
 ['把互斥当同步', 'TLB 当页缓存', '硬链接当软链接',
  '中断与 DMA 二选一理解', 'write 当落盘保证'],
 [('互斥与同步的区别是什么？',
   '互斥保证同一时刻只有一个访问者；同步控制多个访问者的先后次序。'),
  ('死锁与饥饿有什么区别？',
   '死锁是所有相关进程都无法推进；饥饿是部分进程长期得不到资源但系统仍在运行。'),
  ('分页与分段的核心区别是什么？',
   '分页按固定大小划分、消除外部碎片；分段按逻辑单位划分、便于共享与保护。'),
  ('write 返回意味着数据已落盘吗？',
   '不一定，可能只写入页缓存；需要 fsync 等机制保证持久化。')],
 example=('快速判断', '''
看到描述就说出结论，每题五秒：

| 题目 | 答案 | 判断依据 |
| --- | --- | --- |
| 进程切换一定比线程切换慢吗 | 是，要换页表、刷 TLB | 看地址空间换不换 |
| 时间片用完，进程进入什么状态 | 就绪，不是阻塞 | 还能被调度就是就绪 |
| 死锁检测发现环，一定要杀进程吗 | 不一定，可抢占资源或回滚 | 看资源能不能被剥夺 |
| 增加物理内存一定减少缺页吗 | FIFO 下不一定（Belady） | 看算法有没有栈性质 |
| 虚拟内存是为了让程序跑得更快吗 | 不是，是为隔离和超配 | 它反而多了一层转换 |
| 多级页表比单级页表快吗 | 更慢，但省空间 | 层级多一级就多一次访存 |
| `epoll` 是异步 I/O 吗 | 不是，read 仍然同步 | 看拷贝那一步谁来做 |
| 银行家算法判定不安全就会死锁吗 | 不会，只是系统不敢批 | 充分不必要条件 |

**错的题要记的不是答案，是「判断依据」那一列。** 答案会随题目变形，依据不会。

比如第 4 题，下次可能问「LRU 下增加帧数会不会更差」——依据还是同一条：**看算法满不满足栈性质**。LRU 满足，所以不会；FIFO 不满足，所以会。

第 5 题和第 6 题是同一类，都在提醒一件事：**很多机制的目的不是「更快」，而是「让某件原本不可能的事成为可能」**。虚存换来的是隔离和超配，多级页表换来的是省空间——它们都以性能为代价，而这个代价由 TLB 去补偿。
'''),
 advanced=('建立概念地图', '''
把全书挂到一张四层的图上，复习时从任意一点出发都能走通：

<figure class="fig">
<svg viewBox="0 0 760 272" class="dg" role="img" aria-label="图 3：操作系统四层概念地图与层间关系">
<text class="th" x="380" y="28" text-anchor="middle">四层地图，层内对比、层间串联</text>
<rect class="b1" x="40" y="56" width="680" height="44" rx="9"/>
<text class="ts" x="380" y="72" text-anchor="middle" dominant-baseline="middle">执行层</text>
<text class="ts" x="380" y="90" text-anchor="middle" dominant-baseline="middle">进程与线程、状态转换、上下文切换的三种粒度</text>
<rect class="b2" x="40" y="106" width="680" height="44" rx="9"/>
<text class="ts" x="380" y="122" text-anchor="middle" dominant-baseline="middle">协调层</text>
<text class="ts" x="380" y="140" text-anchor="middle" dominant-baseline="middle">调度算法、同步原语、死锁的四个必要条件</text>
<rect class="b3" x="40" y="156" width="680" height="44" rx="9"/>
<text class="ts" x="380" y="172" text-anchor="middle" dominant-baseline="middle">资源层</text>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">地址转换、置换算法、工作集与抖动</text>
<rect class="b5" x="40" y="206" width="680" height="44" rx="9"/>
<text class="ts" x="380" y="222" text-anchor="middle" dominant-baseline="middle">持久层</text>
<text class="ts" x="380" y="240" text-anchor="middle" dominant-baseline="middle">文件组织、索引与分配、缓冲与 I/O 模型</text>
</svg>
<figcaption>图 3：每层内部是对比关系，层与层之间是支撑关系</figcaption>
</figure>

用法是**从任意一点出发，向上和向下各走一步**：

```text
从「缺页」出发
  向下：要读磁盘，于是牵出 I/O 分层和磁盘调度
  向上：当前进程被阻塞，于是牵出状态转换和调度
  横向：缺页率和置换算法、工作集大小都相关
```

```text
从「上下文切换」出发
  向下：要换页表、刷 TLB，于是牵出地址转换
  向上：谁来决定切给谁，于是牵出调度算法
  横向：线程切换、进程切换、跨核迁移，三种代价不同
```

**三个方向都能说出一句话，这个概念才算真掌握。** 只能横向对比（「进程和线程的区别是……」）说明还停在背诵阶段——考试里一旦放进具体情境就答不上来。

复习时间紧的话，优先走**纵向**：顺着「一个进程被创建、被调度、访存缺页、读文件、结束」这条线串一遍，能把四层全部带过，比按章节复习效率高得多。
''')
)

print('os rest done')
