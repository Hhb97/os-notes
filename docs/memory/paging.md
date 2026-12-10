---
level: 进阶
tags: [分页, 页表, 地址转换, TLB, 有效访存时间]
summary: 分页地址转换、页表项结构与 TLB 对有效访存时间的影响，含典型计算题。
---

# 分页与地址转换

> [!ABSTRACT] 一句话版本
> - 分页把进程与内存切成固定大小的页/页框，消除外部碎片。
> - 逻辑地址 = 页号 + 页内偏移；物理地址 = 页框号 + 同一偏移。
> - TLB 缓存页表项，命中时避免一次额外的内存访问。

## 一、地址转换

```text
逻辑地址 32 位，页大小 4 KB = 2^12 B
页号 = 高 20 位，偏移 = 低 12 位
物理地址 = 页框号 × 4KB + 偏移
```

页表项包含有效位、页框号、保护位、脏位与访问位。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：地址转换路径，TLB 命中可跳过内存页表">
<text class="ts" x="380" y="24" text-anchor="middle">分页消除外部碎片，TLB 消除页表延迟</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">逻辑地址</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">页号+偏移</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">TLB</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">命中？</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">页表</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">查页框号</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">物理地址</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">页框+偏移</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">Cache</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">取数据</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">EMAT 计算要分清命中与缺失路径</text>
</svg>
<figcaption>图 1：地址转换路径，TLB 命中可跳过内存页表</figcaption>
</figure>

## 二、多级页表

单级页表在 32 位、4 KB 页时需 2^20 项，约 4 MB。多级页表按需分配，节省空间。

地址划分：一级页号 | 二级页号 | 偏移。

<figure class="fig">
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
</figure>

**省空间的关键不是"表变小了"，而是"没用到的那部分压根不建表"。** 单级页表必须为整个 4 GB 地址空间预留 2^20 个表项（约 4 MB），哪怕进程只用了几 MB；两级页表只需要常驻一个顶级页表，用到哪块才建对应的二级页表。

> [!NOTE] 多级代价
> 每次地址转换要访问多级页表，访存次数变多，所以 **TLB 命中率变得更关键**——没有 TLB 的话，两级页表意味着每次访存都变成三次。

## 三、TLB 与 EMAT

```text
EMAT = h×(TLB访问 + 访存) + (1-h)×(TLB访问 + 页表访问 + 访存)
```

h 是 TLB 命中率。若页表访问也算一次访存，缺失路径要多一次内存访问。

## 四、页大小取舍

| 页变大 | 影响 |
| --- | --- |
| 页表变小 | 节省内存 |
| TLB 命中率提高 | 覆盖更多地址 |
| 页内碎片增大 | 空间浪费 |
| 缺页传输变慢 | 一次读更多数据 |

## 例子：EMAT 计算

TLB 命中率 98%，TLB 查询 1 ns，访存 100 ns，两级页表：

```text
TLB 命中     ： 1 + 100               = 101 ns   概率 98%
TLB 未命中   ： 1 + 100×2 + 100       = 301 ns   概率  2%

EMAT = 0.98 × 101 + 0.02 × 301
     = 98.98 + 6.02
     = 105 ns
```

**对照没有 TLB 的情况**：每次都要走两级页表，`100×2 + 100 = 300 ns`。

```text
有 TLB ： 105 ns
无 TLB ： 300 ns     快 2.9 倍
```

**TLB 只有几十到几百个表项，却顶掉了三分之二的时间**——因为程序的局部性让这几十项覆盖了绝大多数访问。

再看命中率的敏感度：

| TLB 命中率 | EMAT |
| --- | --- |
| 99% | 103 ns |
| 98% | 105 ns |
| 90% | 121 ns |
| 70% | 161 ns |

从 98% 掉到 90%，EMAT 涨 15%；掉到 70%，涨 53%。**TLB 命中率的影响虽然明显，但远不如缺页率那么剧烈**——前面虚存那一页算过，万分之一的缺页率就能贡献 83% 的时间。

所以内存性能的优化顺序是固定的：**先确保不缺页，再提 TLB 命中率，最后才考虑页表层级**。顺序搞反，前面的功夫会被后面的问题全部吃掉。

## 深化：页表项标志位

- 有效位为 0 表示缺页，触发缺页异常。
- 脏位决定替换时是否写回磁盘。
- 访问位用于 LRU 近似算法。

> [!TIP] TLB 与 Cache 顺序
> 先查 TLB 得到物理地址，再用物理地址查 Cache。

## 进阶：大页与 NUMA

大页真正买到的不是「少几个页表项」，是 TLB 能覆盖多大的地址范围：

<figure class="fig">
<svg viewBox="0 0 760 272" class="dg" role="img" aria-label="图 3：同样的 TLB 表项数，大页覆盖的地址范围大几百倍">
<text class="th" x="380" y="28" text-anchor="middle">同样 64 个 TLB 表项，能罩住多大地址</text>
<text class="ts" x="24" y="80" dominant-baseline="middle">4 KB 页</text>
<rect class="b4" x="170" y="62" width="12" height="36" rx="4"/>
<text class="ts" x="196" y="80" dominant-baseline="middle">64 × 4 KB = 256 KB，稍大的工作集就全是未命中</text>
<text class="ts" x="24" y="140" dominant-baseline="middle">2 MB 大页</text>
<rect class="b2" x="170" y="122" width="520" height="36" rx="4"/>
<text class="ts" x="430" y="140" text-anchor="middle" dominant-baseline="middle">64 × 2 MB = 128 MB，整个工作集都罩得住</text>
<text class="ta" x="380" y="186" text-anchor="middle">覆盖范围差 512 倍，而 TLB 本身一个表项都没多</text>
<rect class="bg" x="40" y="200" width="680" height="56" rx="9"/>
<text class="ts" x="380" y="218" text-anchor="middle" dominant-baseline="middle">代价一：内部碎片从平均 2 KB 涨到平均 1 MB</text>
<text class="ts" x="380" y="240" text-anchor="middle" dominant-baseline="middle">代价二：换页粒度变粗，换出一页要写 2 MB</text>
</svg>
<figcaption>图 3：这 512 倍，就是数据库缓冲池坚持用大页的全部理由</figcaption>
</figure>

**适合用大页的三个特征**：工作集大（几百 MB 以上）、地址连续、长期驻留。数据库缓冲池、JVM 堆、大数组计算全部符合。不适合的是小对象零散分配、生命周期短的场景——那样只会放大内碎片。

NUMA 是另一条经常和它一起出现的坑：

```text
双路服务器，每路 CPU 各挂一半内存
本地节点访存    约 80 ns
跨节点访存      约 140 ns     慢 75%
```

**跨节点不是「慢一点」，是接近慢一倍。** 一个线程在节点 0 上跑、内存却分配在节点 1，所有访存都要走跨节点链路。

这件事的麻烦在于它很隐蔽：**内存是在第一次写入时才真正分配到某个节点的**（首次触碰策略）。所以常见的错误模式是——主线程把一大块内存初始化一遍（全部落在节点 0），然后分发给所有线程去用，于是节点 1 上的线程全程跨节点访问。

修法是让**每个线程自己初始化自己要用的那部分**，或者显式用 `numactl` 绑定。这和前面「调度器的缓存亲和」是同一类问题：**计算要靠近它的数据**。

## 常见坑

1. TLB 缺失当缺页
2. 页内偏移在转换时改变
3. EMAT 少算一次访存
4. 认为页越大越好
5. 忽略多级页表的额外访问

## 自测题

> [!QUESTION] 分页如何消除外部碎片？
> 内存按固定页框分配，进程最后一页可能有页内碎片，但不存在分散的小空闲块无法利用的问题。

> [!QUESTION] 逻辑地址与物理地址的页内偏移有什么关系？
> 偏移相同，转换只替换页号为页框号。

> [!QUESTION] TLB 命中与缺页的关系是什么？
> TLB 缺失只是页表项不在快表，查内存页表即可；缺页是页面不在物理内存。

> [!QUESTION] EMA/EMAT 计算中命中与缺失路径有什么区别？
> 命中路径为 TLB 查询+访存；缺失路径还要额外访问内存中的页表。
