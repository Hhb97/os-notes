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

## 深化：RAID5 写惩罚

- 小写需读旧数据、读旧校验、写新数据、写新校验，共四次 IO。
- 大块顺序写效率更高。
- 热备盘可缩短降级窗口。

> [!TIP] 可用性计算
> MTBF 与 MTTR 单位要一致；可用性常用百分比表示。

## 进阶：从 RAID 到分布式存储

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
