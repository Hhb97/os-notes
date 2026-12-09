---
level: 进阶
tags: [磁盘调度, RAID, 寻道, 可靠性]
summary: 磁盘调度算法与 RAID 级别的读写性能、冗余能力与适用场景。
---

# 磁盘调度与 RAID

> [!ABSTRACT] 一句话版本
> - 磁盘调度通过改变请求服务顺序减少寻道时间。
> - SCAN/C-SCAN 比 FCFS 更均衡；SSTF 可能让远端请求饥饿。
> - RAID 通过条带化、镜像与校验平衡性能、容量与可靠性。

## 一、调度算法

| 算法 | 特点 |
| --- | --- |
| FCFS | 公平但寻道长 |
| SSTF | 总寻道少，可能饥饿 |
| SCAN | 电梯式双向扫描 |
| C-SCAN | 单向循环，等待均匀 |
| LOOK/C-LOOK | 只到最远请求，不到磁道端点 |

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：磁盘调度与 RAID 两条优化路径">
<text class="ts" x="380" y="24" text-anchor="middle">调度减少等待，RAID 提升性能与冗余</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">请求队列</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">磁道位置</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">调度</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">FCFS/SCAN</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">磁头移动</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">寻道时间</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">RAID</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">条带/校验</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">可靠性</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">MTBF/MTTR</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">SCAN 均衡 · RAID5 写惩罚 · RAID 不替代备份</text>
</svg>
<figcaption>图 1：磁盘调度与 RAID 两条优化路径</figcaption>
</figure>

## 二、RAID 级别

| 级别 | 冗余 | 读性能 | 写性能 |
| --- | --- | --- | --- |
| RAID 0 | 无 | 高 | 高 |
| RAID 1 | 镜像 | 高 | 中 |
| RAID 5 | 分布校验 | 高 | 中（写需读改写） |
| RAID 6 | 双校验 | 高 | 较低 |
| RAID 10 | 镜像+条带 | 高 | 高 |

<figure class="fig">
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
</figure>

RAID 5 的「写性能中等」具体是怎么回事：改一个数据块，要先**读出旧数据**、**读出旧校验**，算出新校验后再**写数据**、**写校验**——一次逻辑写变成四次物理 I/O，这就是所谓的"写惩罚"。

> [!CAUTION] RAID 不是备份
> 它防的是**磁盘故障**，不防误删除、勒索软件与人为错误——你删掉的文件会被同步删到所有盘上。RAID 和备份解决的是两个不同的问题。

## 三、可靠性指标

MTBF（平均无故障时间）衡量可靠性，MTTR（平均修复时间）衡量可维护性。

可用性 ≈ MTBF / (MTBF + MTTR)。

## 四、SSD 的影响

SSD 没有寻道，传统磁盘调度收益有限；但写放大与磨损均衡成为新的优化对象。

## 例子：可用性计算

```text
MTBF = 10000 小时，MTTR = 2 小时
可用性 = 10000 / (10000 + 2) ≈ 0.9998 = 99.98%

若 MTTR 降到 0.5 小时：
可用性 ≈ 99.995%
```

## 深化：RAID5 写惩罚

- 小写需读旧数据、读旧校验、写新数据、写新校验，共四次 IO。
- 大块顺序写效率更高。
- 热备盘可缩短降级窗口。

> [!TIP] 可用性计算
> MTBF 与 MTTR 单位要一致；可用性常用百分比表示。

## 进阶：从 RAID 到分布式存储

RAID 的思想在分布式系统中扩展为：

- 副本（类似 RAID 1）；
- 纠删码（类似 RAID 5/6）；
- 分片与并行读写（类似 RAID 0）。

区别在于网络延迟与节点故障概率远高于单机磁盘。

## 常见坑

1. 认为 SSTF 最公平
2. 把 RAID 当备份
3. 忽略 RAID5 写惩罚
4. SSD 仍套用寻道调度优化
5. 可用性公式忘加 MTTR

## 自测题

> [!QUESTION] SCAN 与 C-SCAN 的区别是什么？
> SCAN 双向扫描，C-SCAN 单向到端点后快速回到起点，等待更均匀。

> [!QUESTION] SSTF 的问题是什么？
> 远端请求可能长期得不到服务，产生饥饿。

> [!QUESTION] RAID 5 的特点是什么？
> 条带化加分布式校验，允许坏一块盘，写操作有读改写惩罚。

> [!QUESTION] 为什么 RAID 不能替代备份？
> RAID 只防磁盘故障，无法防止误删除、勒索软件或站点级灾难。
