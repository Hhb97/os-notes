---
level: 进阶
tags: [文件分配, 连续分配, 链式分配, 索引分配, FAT]
summary: 连续、链式与索引三种文件分配方式的空间利用、访问速度与可靠性比较。
---

# 目录与文件分配

> [!ABSTRACT] 一句话版本
> - 文件分配解决「文件的逻辑块放到哪些物理块」的问题。
> - 连续分配快但难扩展且有外部碎片；链式分配省空间但随机访问慢；索引分配折中但需索引块。
> - FAT 把链表指针集中到文件分配表，兼顾顺序与随机访问。

## 一、三种方式

| 方式 | 优点 | 缺点 |
| --- | --- | --- |
| 连续分配 | 顺序/随机访问都快 | 外部碎片，文件难增长 |
| 隐式链接 | 无外部碎片，易增长 | 随机访问需遍历 |
| 显式链接(FAT) | 链式但指针集中 | FAT 需常驻内存 |
| 索引分配 | 支持随机访问 | 索引块开销 |

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：逻辑块到物理块的映射是文件分配的核心">
<text class="ts" x="380" y="24" text-anchor="middle">分配方式决定「找块成本」</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">逻辑块号</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">文件内偏移</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">分配方式</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">连续/链/索引</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">地址映射</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">物理块号</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">读取</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">访问磁盘</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">缓存</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">页缓存</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">连续快 · 链式省 · 索引折中 · FAT 集中指针</text>
</svg>
<figcaption>图 1：逻辑块到物理块的映射是文件分配的核心</figcaption>
</figure>

## 二、索引分配细节

每个文件有索引块，存放数据块地址。大文件用多级索引、链接索引或混合索引（直接/间接地址）。

<figure class="fig">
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
</figure>

> [!TIP] 常考计算
> 给定块大小与地址长度，求混合索引支持的最大文件长度。关键是先算**一个块能放多少个地址**：块 4 KB、地址 4 B 时就是 1024 个，后面所有倍数都从这个数来。
> 设计上的巧思在于：小文件只用直接块，一次寻址就能拿到数据；只有大文件才需要多绕一两跳间接块。

## 三、空闲空间管理

- 空闲表/链表；
- 位示图：每一位对应一个块，占用小、查找快；
- 成组链接：Unix 风格，兼顾效率与可靠性。

## 四、选择依据

顺序访问为主可用连续或链式；随机访问多用索引；小文件系统用 FAT 简单可靠。

## 例子：索引容量计算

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

## 深化：FAT 的取舍

- FAT 表常驻内存，随机访问比隐式链接快。
- 大磁盘 FAT 表本身占用大量内存。
- FAT 中的坏块标记是早期可靠性的简单做法。

> [!TIP] 位示图计算
> 块数 N 时位示图需要 N/8 字节；常用字长单位换算。

## 进阶：日志结构文件系统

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

## 常见坑

1. 认为链式分配支持高效随机访问
2. 索引分配不需要索引块
3. 混淆位示图与空闲链表
4. 连续分配适合频繁增长文件
5. 忽略 FAT 的内存占用

## 自测题

> [!QUESTION] 连续分配的主要问题是什么？
> 外部碎片与文件难以动态增长。

> [!QUESTION] 隐式链接分配为什么随机访问慢？
> 必须从链头逐块读取指针才能找到目标块。

> [!QUESTION] 索引分配如何支持大文件？
> 使用多级索引、链接索引或混合索引（直接+间接地址）。

> [!QUESTION] FAT 相比隐式链接的优势是什么？
> 链接指针集中在 FAT 表中并可常驻内存，随机访问不必逐块读磁盘上的指针。
