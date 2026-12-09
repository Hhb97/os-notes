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
<text class="ts" x="197" y="127" text-anchor="middle" dominant-baseline="middle">缓冲A</text>
<rect class="b3" x="255" y="110" width="95" height="34" rx="7"/>
<text class="ts" x="302" y="127" text-anchor="middle" dominant-baseline="middle">缓冲B</text>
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
 example=('索引容量计算', '''```text
块大小 4 KB，磁盘地址 4 B
单级索引可存 4096/4 = 1024 个地址
每块 4 KB → 单级索引文件最大 1024 × 4 KB = 4 MB

混合索引：10 个直接地址 + 1 个一级间接
最大 ≈ 10×4KB + 1024×4KB ≈ 4.04 MB
```'''),
 advanced=('日志结构文件系统', '''LFS 把整个磁盘当作日志，顺序追加写入，再异步回收旧块：

- 写性能高，适合写多读少；
- 垃圾回收复杂；
- 崩溃一致性相对简单。

它与传统原地更新文件系统形成鲜明对比，体现了「以顺序换随机」的思想。''')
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
 example=('可用性计算', '''```text
MTBF = 10000 小时，MTTR = 2 小时
可用性 = 10000 / (10000 + 2) ≈ 0.9998 = 99.98%

若 MTTR 降到 0.5 小时：
可用性 ≈ 99.995%
```'''),
 advanced=('从 RAID 到分布式存储', '''RAID 的思想在分布式系统中扩展为：

- 副本（类似 RAID 1）；
- 纠删码（类似 RAID 5/6）；
- 分片与并行读写（类似 RAID 0）。

区别在于网络延迟与节点故障概率远高于单机磁盘。''')
)

write(
 'io/driver','基础',['I/O系统','设备驱动','设备独立性','中断'],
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
  ['驱动Bug可能导致内核崩溃，比普通应用危害大。',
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
 example=('一次 read 的分层', '''```text
应用 read(fd, buf, n)
  → 系统调用入口
  → 设备独立层检查权限与缓冲
  → 驱动把请求转成设备命令
  → 设备完成并中断
  → 中断处理标记完成，唤醒等待进程
  → 数据返回用户缓冲
```'''),
 advanced=('异步 I/O 与轮询', '''传统 I/O 用中断通知，但高频设备下中断本身成为开销。优化方向：

- 轮询模式驱动（DPDK/SPDK）主动检查完成队列；
- io_uring 用共享环形缓冲区批量提交/收割；
- 混合模式在低负载用中断、高负载切轮询。

这与网络协议栈的「减少陷入次数」思想一致。''')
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
 example=('循环缓冲判空判满', '''```c
// 留一个空槽：head == tail 为空
// (tail + 1) % N == head 为满
if ((tail + 1) % N != head) {
    buf[tail] = item;
    tail = (tail + 1) % N;
}
```'''),
 advanced=('DMA 与内存屏障', '''多核系统上，DMA 完成标志与数据可见性需要内存屏障：

- 设备写内存后，CPU 需要 acquire 语义才能看到最新数据；
- CPU 提交描述符给设备前，需要 release 语义确保描述符先可见；
- 驱动常用 `dma_rmb()` / `dma_wmb()` 这类专用屏障。

这解释了为什么「标志已置位但数据还是旧的」这类 bug 很难复现。''')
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
 example=('综合题', '''```text
页大小 4 KB，逻辑地址 0x12345678
页号 = 0x12345，偏移 = 0x678
若页表中页号 0x12345 → 页框 0xABCDE
物理地址 = 0xABCDE000 + 0x678 = 0xABCDE678
```'''),
 advanced=('从计算到机制', '''每个公式背后都是机制：

- 周转时间来自进程从到达到完成的真实时间线；
- EMAT 来自 TLB 命中和缺失两条不同路径；
- 磁盘访问时间来自机械运动的三段；
- 银行家算法来自「试分配后是否仍能全部完成」。

能讲清机制，题目变形也不怕。''')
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
 example=('快速判断', '''```text
两个线程同时更新计数器 → 互斥问题
消费者等生产者放入数据 → 同步问题
两人互等对方手里的资源 → 死锁
低优先级任务一直得不到 CPU → 饥饿
```'''),
 advanced=('建立概念地图', '''把易混点放进层次图：

- 并发层：进程 → 线程 → 同步 → 死锁；
- 内存层：分区 → 分页 → 分段 → 置换；
- 文件层：目录 → inode → 分配 → 缓存；
- I/O 层：中断 → DMA → 缓冲 → 驱动。

复习时从任一点出发能说出它与上下层的关系，说明真正理解了。''')
)

print('os rest done')
