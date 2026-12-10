---
level: 基础
tags: [内存管理, 分区, 内部碎片, 外部碎片, 首次适应]
summary: 连续分配管理：单一分区、固定分区与动态分区，内部碎片与外部碎片的成因与区别。
---

# 内存管理与分区

> [!ABSTRACT] 一句话版本
> - 连续分配要求进程占据一整块连续内存，简单但碎片问题突出。
> - 固定分区产生内部碎片；动态分区产生外部碎片。
> - 首次适应、最佳适应与最坏适应是常见的动态分区放置算法。

## 一、连续分配方式

| 方式 | 特点 | 碎片 |
| --- | --- | --- |
| 单一连续 | 系统区+用户区 | 浪费大 |
| 固定分区 | 预先划分等/不等长区 | 内部碎片 |
| 动态分区 | 按进程大小分配 | 外部碎片 |

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：内部碎片在块内，外部碎片在块间">
<text class="ts" x="380" y="24" text-anchor="middle">连续分配的宿命是碎片</text>
<rect class="b1" x="25" y="66" width="140" height="46" rx="9"/>
<rect class="b2" x="190" y="66" width="140" height="46" rx="9"/>
<rect class="b3" x="355" y="66" width="140" height="46" rx="9"/>
<rect class="b5" x="520" y="66" width="215" height="46" rx="9"/>
<line class="l" x1="165" y1="89" x2="190" y2="89" marker-end="url(#arr)"/>
<line class="l" x1="330" y1="89" x2="355" y2="89" marker-end="url(#arr)"/>
<line class="l" x1="495" y1="89" x2="520" y2="89" marker-end="url(#arr)"/>
<text class="ts" x="95" y="80" text-anchor="middle" dominant-baseline="middle">已分配 100</text>
<text class="ts" x="95" y="99" text-anchor="middle" dominant-baseline="middle">内部碎片</text>
<text class="ts" x="260" y="80" text-anchor="middle" dominant-baseline="middle">空闲 30</text>
<text class="ts" x="260" y="99" text-anchor="middle" dominant-baseline="middle">外部碎片</text>
<text class="ts" x="425" y="80" text-anchor="middle" dominant-baseline="middle">已分配 80</text>
<text class="ts" x="425" y="99" text-anchor="middle" dominant-baseline="middle">内部碎片</text>
<text class="ts" x="627" y="80" text-anchor="middle" dominant-baseline="middle">空闲 90</text>
<text class="ts" x="627" y="99" text-anchor="middle" dominant-baseline="middle">无法容纳大进程</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">固定分区→内部 · 动态分区→外部 · 紧凑可合并</text>
</svg>
<figcaption>图 1：内部碎片在块内，外部碎片在块间</figcaption>
</figure>

## 二、碎片

**内部碎片**：分配给进程的空间大于实际需要，多出的部分在分区内部浪费。

**外部碎片**：总空闲空间足够，但不连续，无法容纳新进程。

<figure class="fig">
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
</figure>

> [!TIP] 区分技巧
> 碎片在「已分配块内部」是内部；在「块之间」是外部。
> 两者的解法也不同：**内部碎片靠减小分配粒度**（分区分得更细、页分得更小），**外部碎片靠紧凑或分页**（把分散的空闲合并，或干脆不要求连续）。分页之所以能消除外部碎片，正是因为它放弃了"进程必须占一块连续物理内存"这个前提。

## 三、放置算法

- **首次适应**：从头找第一个够大的空闲块，快且常用；
- **最佳适应**：找最小够大块，保留大块但产生很多小碎片；
- **最坏适应**：找最大块，碎片较均匀但很快耗尽大块。

## 四、紧凑技术

移动已分配分区，把外部碎片合并成大块。代价是要修改进程地址或依赖动态重定位，且移动期间暂停进程。

## 例子：碎片计算

**固定分区**：四个分区 8、16、32、64 MB，来了四个作业 6、12、20、50 MB：

```text
作业 6  → 8 MB 分区，内碎片 2 MB
作业 12 → 16 MB 分区，内碎片 4 MB
作业 20 → 32 MB 分区，内碎片 12 MB
作业 50 → 64 MB 分区，内碎片 14 MB
内碎片合计 32 MB，占 120 MB 总容量的 27%
```

**可变分区**：按需分配，没有内碎片。但反复分配释放之后：

```text
运行一段时间后，空闲空间总共 40 MB
却散成 12 个小块，最大的一块只有 8 MB
此时来一个 10 MB 的作业 → 装不下
```

空间够但用不了，这就是**外碎片**。解决要靠紧凑（把所有进程往一头挪），而紧凑要暂停所有进程、搬动大量内存——代价太高，实际很少做。

**分页**：把内存切成固定大小的页，彻底消掉外碎片。

```text
页大小 4 KB，每个进程平均浪费半页 = 2 KB
1000 个进程 → 内碎片合计 2 MB
相对几十 GB 的内存，占比几乎可以忽略
```

| 方案 | 内碎片 | 外碎片 | 代价 |
| --- | --- | --- | --- |
| 固定分区 | 严重（27%） | 无 | 简单 |
| 可变分区 | 无 | 严重 | 要紧凑 |
| **分页** | **很小（半页）** | **无** | 要页表与 MMU |

**分页赢在它把「碎片」这个问题的规模从「MB 级」压到了「KB 级」**——代价是需要硬件支持，而这正是前面说的「OS 的能力上界由硬件给定」。

## 深化：最佳适应不一定最好

- 它保留大块，但会产生大量难以利用的小碎片。
- 首次适应实际性能常更好，因为局部性更好。

> [!TIP] 分页解决什么
> 分页把连续要求打破，从根源上消除外部碎片，但仍有页内碎片。

## 进阶：从分区到分页

三种内存管理方式的碎片形态完全不同：

<figure class="fig">
<svg viewBox="0 0 760 272" class="dg" role="img" aria-label="图 3：固定分区、可变分区与分页三种方式的碎片对比">
<text class="th" x="380" y="28" text-anchor="middle">碎片从 MB 级被压到 KB 级</text>
<text class="ts" x="24" y="80" dominant-baseline="middle">固定分区</text>
<rect class="b2" x="130" y="62" width="90" height="36" rx="5"/>
<rect class="b4" x="220" y="62" width="30" height="36" rx="5"/>
<rect class="b2" x="250" y="62" width="130" height="36" rx="5"/>
<rect class="b4" x="380" y="62" width="50" height="36" rx="5"/>
<rect class="b2" x="430" y="62" width="180" height="36" rx="5"/>
<rect class="b4" x="610" y="62" width="110" height="36" rx="5"/>
<text class="ts" x="380" y="118" text-anchor="middle">红色是内碎片，装不满的那部分永远浪费着</text>
<text class="ts" x="24" y="156" dominant-baseline="middle">可变分区</text>
<rect class="b2" x="130" y="138" width="110" height="36" rx="5"/>
<rect class="b4" x="240" y="138" width="24" height="36" rx="5"/>
<rect class="b2" x="264" y="138" width="90" height="36" rx="5"/>
<rect class="b4" x="354" y="138" width="36" height="36" rx="5"/>
<rect class="b2" x="390" y="138" width="140" height="36" rx="5"/>
<rect class="b4" x="530" y="138" width="28" height="36" rx="5"/>
<rect class="b2" x="558" y="138" width="120" height="36" rx="5"/>
<rect class="b4" x="678" y="138" width="42" height="36" rx="5"/>
<text class="ts" x="380" y="194" text-anchor="middle">红色是外碎片，加起来够用，单块都不够用</text>
<text class="ta" x="380" y="228" text-anchor="middle">分页把碎片锁死在「每进程半页」，约 2 KB</text>
<rect class="bg" x="40" y="242" width="680" height="28" rx="9"/>
<text class="ts" x="380" y="256" text-anchor="middle" dominant-baseline="middle">代价是要有页表和 MMU，这正是硬件给的那条上界</text>
</svg>
<figcaption>图 3：上面两行的红块位置不同，解决办法也完全不同</figcaption>
</figure>

页大小本身也是一道取舍题：

| 页大小 | 内碎片 | 页表项数 | TLB 覆盖范围 |
| --- | --- | --- | --- |
| 1 KB | 平均 0.5 KB | 很多 | 很小 |
| 4 KB | 平均 2 KB | 适中 | 适中 |
| 2 MB（大页） | **平均 1 MB** | 很少 | **很大** |

4 KB 成为事实标准，是因为它在三列之间取得了平衡。大页把内碎片放大了五百倍，但换来 TLB 覆盖范围的巨大提升——**所以它只适合工作集大且连续的场景**，下一页会算这笔账。

还有一个常被忽略的影响：**页越小，缺页中断越频繁**。页从 4 KB 缩到 1 KB，读同样的数据要触发四倍的缺页。而缺页的开销（几微秒到几毫秒）远大于那点内碎片的价值，所以页也不能一味往小做。

## 常见坑

1. 把内部碎片与外部碎片混淆
2. 认为最佳适应总最优
3. 紧凑不需要重定位
4. 动态分区产生内部碎片
5. 固定分区完全没有碎片

## 自测题

> [!QUESTION] 内部碎片与外部碎片的区别是什么？
> 内部碎片是分配块内部未使用空间；外部碎片是空闲块分散在已分配块之间。

> [!QUESTION] 固定分区与动态分区分别产生什么碎片？
> 固定分区产生内部碎片；动态分区产生外部碎片。

> [!QUESTION] 首次适应算法的特点是什么？
> 从空闲链表头开始找第一个足够大的块，速度快、实现简单，实际效果常较好。

> [!QUESTION] 紧凑技术的作用与代价是什么？
> 合并外部碎片成大块；代价是移动进程并更新地址或依赖重定位，期间影响运行。
