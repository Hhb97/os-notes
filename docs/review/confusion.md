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
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 1：几组易混概念各自比较的维度">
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
<figcaption>图 1：先找到比较的维度，区别自然就出来了</figcaption>
</figure>

**记忆这些对比的关键，是先确认「在比哪个维度」。** 进程和线程比的是"资源分配单位 vs 调度单位"，互斥和同步比的是"排他 vs 先后"——维度找对了，区别自然就出来了，不需要硬背。

而且很多所谓的"区别"其实是**不同维度的东西**，根本不构成对立。比如 TLB 和页缓存：一个缓存地址映射、一个缓存文件内容，各管各的，没有可比性。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 2：易混概念的四个板块">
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
<figcaption>图 2：易混概念的四个板块</figcaption>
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

## 深化：主动回忆

- 合上书自问「死锁和饥饿有什么区别」，能说清才算掌握。
- 把错题对应的易混组标出来，优先复习。

> [!TIP] 不要只背定义
> 能说清区别还不够，要能在题目情境中选择。

## 进阶：建立概念地图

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
