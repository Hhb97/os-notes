---
level: 进阶
tags: [缓冲, 高速缓存, DMA, 双缓冲, 一致性]
summary: 缓冲与缓存的区别、单/双缓冲与循环缓冲，以及 DMA 缓冲区的生命周期与一致性问题。
---

# 缓冲、高速缓存与 DMA

> [!ABSTRACT] 一句话版本
> - 缓冲用于平滑速度差异与匹配数据粒度；缓存用于重复利用最近数据。
> - 单缓冲简单但生产消费互相等待；双缓冲与循环缓冲提高并行度。
> - DMA 缓冲区在传输期间不能被修改或释放，还要考虑缓存一致性。

## 一、缓冲 vs 缓存

| 维度 | 缓冲 buffer | 缓存 cache |
| --- | --- | --- |
| 目的 | 平滑速度/粒度差异 | 加速重复访问 |
| 数据 | 通常在途中 | 是副本 |
| 典型 | 打印缓冲、DMA 缓冲 | 页缓存、磁盘缓存 |

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：缓冲在生产者与消费者之间平滑速度差">
<text class="ts" x="380" y="24" text-anchor="middle">缓冲解决速度差，缓存解决重复访问</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">生产者</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">写缓冲</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">缓冲区</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">单/双/循环</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">消费者</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">读缓冲</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">DMA</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">设备直写</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">一致性</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">Cache 无效化</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">DMA 缓冲有生命周期与一致性约束</text>
</svg>
<figcaption>图 1：缓冲在生产者与消费者之间平滑速度差</figcaption>
</figure>

## 二、缓冲形式

- **单缓冲**：生产者写入时消费者不能读；
- **双缓冲**：一个写、一个读交替；
- **循环缓冲**：用头尾指针管理多个槽位，适合连续流。

<figure class="fig">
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
</figure>

三种形式的差别就是**生产和消费能不能同时进行**：单缓冲只能串行，双缓冲能一写一读重叠，循环缓冲用多个槽位进一步吸收速度波动。

循环缓冲要处理满/空判断，常用「留一个空槽」区分：`head == tail` 为空，`(tail+1) % n == head` 为满。

## 三、DMA 缓冲

DMA 期间：

1. 缓冲区必须驻留内存，不能换出；
2. CPU 不应修改同一区域；
3. 传输完成中断后再交给应用。

> [!CAUTION] 缓存一致性
> 设备写内存后，CPU Cache 中可能有旧副本；DMA 前后需要必要的缓存无效化/刷新。

## 四、页缓存

文件读写先经过页缓存：读命中直接返回；写常先写缓存再异步回写。

这提升性能，但掉电时可能丢失未写回数据，需要 fsync 语义。

## 例子：循环缓冲判空判满

```c
// 留一个空槽：head == tail 为空
// (tail + 1) % N == head 为满
if ((tail + 1) % N != head) {
    buf[tail] = item;
    tail = (tail + 1) % N;
}
```

## 深化：fsync 的意义

- write 返回只表示数据进入页缓存。
- fsync 强制写回磁盘，保证掉电后数据仍在。
- 数据库依赖 WAL 与 fsync 保证持久性。

> [!TIP] 零拷贝与缓冲
> 减少缓冲次数能降低拷贝开销，但会减少中间处理机会。

## 进阶：DMA 与内存屏障

多核系统上，DMA 完成标志与数据可见性需要内存屏障：

- 设备写内存后，CPU 需要 acquire 语义才能看到最新数据；
- CPU 提交描述符给设备前，需要 release 语义确保描述符先可见；
- 驱动常用 `dma_rmb()` / `dma_wmb()` 这类专用屏障。

这解释了为什么「标志已置位但数据还是旧的」这类 bug 很难复现。

## 常见坑

1. 把 buffer 当 cache 用
2. DMA 期间修改缓冲区
3. 循环缓冲满空判断错误
4. 认为 write 返回即落盘
5. 忽略 DMA 与 Cache 一致性

## 自测题

> [!QUESTION] 缓冲与缓存的区别是什么？
> 缓冲平滑速度或粒度差异，数据通常在传输途中；缓存保存副本以加速重复访问。

> [!QUESTION] 双缓冲相比单缓冲的优势是什么？
> 一个缓冲被写时另一个可被读，减少生产与消费的相互等待。

> [!QUESTION] DMA 期间缓冲区为什么不能释放？
> 设备仍在按物理地址读写；释放或换出会导致数据写到错误位置。

> [!QUESTION] 为什么需要 fsync？
> write 可能只写入页缓存；fsync 强制回写磁盘，保证掉电后数据持久。
