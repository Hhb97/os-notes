---
level: 基础
tags: [易混概念, 对比, 复习]
summary: 操作系统易混概念对比：进程/线程、互斥/同步、死锁/饥饿、分页/分段、缓冲/缓存等。
---

# 易混概念对比

> [!ABSTRACT] 一句话版本
> - 易混点不是定义不会，而是场景一变就分不清。
> - 每组概念用「判断标准 + 典型例子」记忆。
> - 本页集中整理最容易丢分的几组概念。

## 一、并发类

| 对比 | 判断标准 |
| --- | --- |
| 进程 vs 线程 | 资源分配单位 vs 调度单位 |
| 互斥 vs 同步 | 防止同时进入 vs 控制先后顺序 |
| 死锁 vs 饥饿 | 谁都无法推进 vs 长期得不到服务 |
| 抢占 vs 非抢占 | 能否中途剥夺 CPU |

<figure class="fig">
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
</figure>

**记忆这些对比的关键，是先确认「在比哪个维度」。** 进程和线程比的是"资源分配单位 vs 调度单位"，互斥和同步比的是"排他 vs 先后"——维度找对了，区别自然就出来了，不需要硬背。

而且很多所谓的"区别"其实是**不同维度的东西**，根本不构成对立。比如 TLB 和页缓存：一个缓存地址映射、一个缓存文件内容，各管各的，没有可比性。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：易混概念的四个板块">
<text class="ts" x="380" y="24" text-anchor="middle">对比记忆比孤立记忆牢靠</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">并发</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">进程/同步/死锁</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">内存</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">碎片/分页</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">文件</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">链接/缓存</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">I/O</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">中断/DMA</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">复习</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">判断标准</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">每组都要有判断标准和例子</text>
</svg>
<figcaption>图 1：易混概念的四个板块</figcaption>
</figure>

## 二、内存类

| 对比 | 判断标准 |
| --- | --- |
| 内部碎片 vs 外部碎片 | 块内浪费 vs 块间浪费 |
| 分页 vs 分段 | 固定大小 vs 逻辑单位 |
| TLB vs 页缓存 | 缓存地址映射 vs 缓存文件内容 |
| 缺页 vs 交换 | 单页按需调入 vs 整进程换出 |

## 三、文件与 I/O

| 对比 | 判断标准 |
| --- | --- |
| 缓冲 vs 缓存 | 平滑速度差 vs 复用最近数据 |
| 硬链接 vs 软链接 | 同一 inode vs 保存路径 |
| 中断 vs DMA | 处理事件 vs 搬运数据 |
| write vs fsync | 进入缓存 vs 落盘 |

## 四、复习建议

- 每组写一句「什么时候用哪个」；
- 用一道题验证判断标准；
- 考前只看这张表，不再通读教材。

## 例子：快速判断

```text
两个线程同时更新计数器 → 互斥问题
消费者等生产者放入数据 → 同步问题
两人互等对方手里的资源 → 死锁
低优先级任务一直得不到 CPU → 饥饿
```

## 深化：主动回忆

- 合上书自问「死锁和饥饿有什么区别」，能说清才算掌握。
- 把错题对应的易混组标出来，优先复习。

> [!TIP] 不要只背定义
> 能说清区别还不够，要能在题目情境中选择。

## 进阶：建立概念地图

把易混点放进层次图：

- 并发层：进程 → 线程 → 同步 → 死锁；
- 内存层：分区 → 分页 → 分段 → 置换；
- 文件层：目录 → inode → 分配 → 缓存；
- I/O 层：中断 → DMA → 缓冲 → 驱动。

复习时从任一点出发能说出它与上下层的关系，说明真正理解了。

## 常见坑

1. 把互斥当同步
2. TLB 当页缓存
3. 硬链接当软链接
4. 中断与 DMA 二选一理解
5. write 当落盘保证

## 自测题

> [!QUESTION] 互斥与同步的区别是什么？
> 互斥保证同一时刻只有一个访问者；同步控制多个访问者的先后次序。

> [!QUESTION] 死锁与饥饿有什么区别？
> 死锁是所有相关进程都无法推进；饥饿是部分进程长期得不到资源但系统仍在运行。

> [!QUESTION] 分页与分段的核心区别是什么？
> 分页按固定大小划分、消除外部碎片；分段按逻辑单位划分、便于共享与保护。

> [!QUESTION] write 返回意味着数据已落盘吗？
> 不一定，可能只写入页缓存；需要 fsync 等机制保证持久化。
