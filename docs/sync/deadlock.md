---
level: 进阶
tags: [死锁, 银行家算法, 安全序列, 资源分配]
summary: 死锁四个必要条件、预防/避免/检测/恢复策略，以及银行家算法的安全序列判断。
---

# 死锁与银行家算法

> [!ABSTRACT] 一句话版本
> - 死锁是多个进程互相等待对方持有的资源，谁都无法推进。
> - 四个必要条件：互斥、占有等待、不可剥夺、循环等待；破坏任一即可预防。
> - 银行家算法在分配前检查是否仍存在安全序列，属于死锁避免。

## 一、四个必要条件

1. **互斥**：资源一次只能一个进程用；
2. **占有并等待**：持有资源同时申请新资源；
3. **不可剥夺**：已分配资源不能强行抢走；
4. **循环等待**：存在进程—资源的环形链。

<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 1：资源分配图中进程与资源构成的环形等待">
<text class="th" x="380" y="34" text-anchor="middle">资源分配图里的环 = 循环等待</text>
<rect class="b1" x="160" y="70" width="110" height="40" rx="9"/>
<text class="tb" x="215" y="90" text-anchor="middle" dominant-baseline="middle">P1</text>
<text class="ts" x="325" y="82" text-anchor="middle">请求</text>
<line class="la" x1="270" y1="90" x2="380" y2="90" marker-end="url(#arr-a)"/>
<rect class="b3" x="380" y="70" width="110" height="40" rx="9"/>
<text class="tb" x="435" y="90" text-anchor="middle" dominant-baseline="middle">R1</text>
<text class="ts" x="500" y="138" dominant-baseline="middle">已分配</text>
<line class="l" x1="435" y1="110" x2="435" y2="158" marker-end="url(#arr)"/>
<rect class="b1" x="380" y="158" width="110" height="40" rx="9"/>
<text class="tb" x="435" y="178" text-anchor="middle" dominant-baseline="middle">P2</text>
<text class="ts" x="325" y="170" text-anchor="middle">请求</text>
<line class="la" x1="380" y1="178" x2="270" y2="178" marker-end="url(#arr-a)"/>
<rect class="b3" x="160" y="158" width="110" height="40" rx="9"/>
<text class="tb" x="215" y="178" text-anchor="middle" dominant-baseline="middle">R2</text>
<text class="ts" x="110" y="138" dominant-baseline="middle">已分配</text>
<line class="l" x1="215" y1="158" x2="215" y2="110" marker-end="url(#arr)"/>
<rect class="bg" x="40" y="210" width="680" height="28" rx="9"/>
<text class="ts" x="380" y="224" text-anchor="middle" dominant-baseline="middle">每类资源只有一个实例时，有环就是死锁；多实例时环只是必要条件</text>
</svg>
<figcaption>图 1：画出资源分配图，循环等待就从抽象条件变成看得见的环</figcaption>
</figure>

四个条件里最直观的是**循环等待**——画出资源分配图，它就从抽象条件变成一个看得见的环。

> [!TIP] 记忆法
> 「互、占、不、环」四个字，破坏任一条件就不会死锁。
> 注意有环不一定死锁：**每类资源只有一个实例时，有环就是死锁**；若某类资源有多个实例，环只是必要条件，还要看能不能找到安全序列。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 2：银行家算法的请求检查流程">
<text class="ts" x="380" y="24" text-anchor="middle">银行家只保证「永远不会不安全」</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">请求资源</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">Request</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">检查上限</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">≤ Need</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">检查可用</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">≤ Available</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">试分配</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">更新矩阵</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">安全序列</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">允许/回滚</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">Need=Max-Allocation · 安全序列存在才分配</text>
</svg>
<figcaption>图 2：银行家算法的请求检查流程</figcaption>
</figure>

## 二、四种策略

| 策略 | 思路 | 代价 |
| --- | --- | --- |
| 预防 | 破坏必要条件 | 资源利用率低 |
| 避免 | 分配前检查安全性 | 需要预先知道最大需求 |
| 检测 | 定期检测死锁 | 检测开销 |
| 恢复 | 撤销进程/剥夺资源 | 可能造成损失 |

## 三、银行家算法

数据结构：`Available`、`Max`、`Allocation`、`Need = Max - Allocation`。

请求 `Request_i` 时：

1. `Request_i ≤ Need_i` 且 `Request_i ≤ Available`；
2. 试分配，更新各矩阵；
3. 执行安全性算法，存在安全序列则允许，否则回滚。

## 四、安全性算法

从 `Work = Available` 开始，反复找 `Need_i ≤ Work` 的进程，分配后 `Work += Allocation_i`，标记完成。

若所有进程都能完成，则系统安全。

## 例子：安全性检查示例

三类资源 A=10、B=5、C=7，当前 Available = (3,3,2)：

```text
      Allocation    Max       Need
P0     0 1 0       7 5 3     7 4 3
P1     2 0 0       3 2 2     1 2 2
P2     3 0 2       9 0 2     6 0 0
P3     2 1 1       2 2 2     0 1 1
P4     0 0 2       4 3 3     4 3 1
```

逐个试，找能被满足的进程：

```text
Available (3,3,2)
  P1 需要 (1,2,2) ≤ (3,3,2)  → 可以，跑完归还 → (5,3,2)
  P3 需要 (0,1,1) ≤ (5,3,2)  → 可以，跑完归还 → (7,4,3)
  P4 需要 (4,3,1) ≤ (7,4,3)  → 可以，跑完归还 → (7,4,5)
  P2 需要 (6,0,0) ≤ (7,4,5)  → 可以，跑完归还 → (10,4,7)
  P0 需要 (7,4,3) ≤ (10,4,7) → 可以
安全序列：P1 → P3 → P4 → P2 → P0
```

**找到一条就够，不用找全部。** 存在任意一条安全序列，这个状态就是安全的。

两个常被问住的点：

**「安全」不等于「不会死锁」，而是「一定不会」。** 它是充分条件：安全状态一定不死锁；不安全状态**未必**死锁，只是系统不敢冒这个险。所以银行家算法是偏保守的——它会拒绝一些其实没问题的请求。

**这个算法为什么几乎没有真实系统在用？** 三个硬条件：要预先知道每个进程的最大需求（现实中拿不到）、资源种类和数量要固定（现实中设备会插拔）、每次请求都要跑一遍 O(n²m) 的检查（请求频繁时开销大）。**三条在通用系统里一条都不成立。**

## 深化：银行家的限制

- 需要事先声明最大资源需求，现实中常难以准确知道。
- 只考虑资源数量，不考虑进程优先级与时间约束。
- 开销随进程与资源类型数量增长。

> [!TIP] 死锁与饥饿不同
> 死锁是互相等待无法推进；饥饿是长期得不到资源但系统仍在运行。

## 进阶：实际系统的选择

教科书讲四种死锁处理策略，真实系统的采用情况很不均匀：

<figure class="fig">
<svg viewBox="0 0 760 282" class="dg" role="img" aria-label="图 3：四种死锁处理策略在真实系统中的实际采用情况">
<text class="th" x="380" y="28" text-anchor="middle">四种策略，通用系统只用了两种</text>
<rect class="b2" x="40" y="62" width="190" height="38" rx="8"/>
<text class="ts" x="135" y="81" text-anchor="middle" dominant-baseline="middle">预防：破坏四条件</text>
<text class="ta" x="250" y="86">部分采用，比如规定加锁顺序</text>
<rect class="b4" x="40" y="108" width="190" height="38" rx="8"/>
<text class="ts" x="135" y="127" text-anchor="middle" dominant-baseline="middle">避免：银行家算法</text>
<text class="ta" x="250" y="132">几乎不用，前提条件拿不到</text>
<rect class="b3" x="40" y="154" width="190" height="38" rx="8"/>
<text class="ts" x="135" y="173" text-anchor="middle" dominant-baseline="middle">检测与恢复</text>
<text class="ta" x="250" y="178">数据库在用，回滚代价可控</text>
<rect class="b2" x="40" y="200" width="190" height="38" rx="8"/>
<text class="ts" x="135" y="219" text-anchor="middle" dominant-baseline="middle">鸵鸟策略：不管</text>
<text class="ta" x="250" y="224">通用操作系统的实际选择</text>
<text class="ta" x="380" y="258" text-anchor="middle">因为死锁在通用系统里很罕见，而预防的代价天天都在付</text>
</svg>
<figcaption>图 3：选哪一种，取决于「出一次事的代价」与「天天防着的代价」哪个大</figcaption>
</figure>

**数据库为什么能用检测与恢复？** 因为它有两个通用操作系统没有的条件：

- **事务天然可回滚。** 选一个牺牲者撤销，代价是重做一次事务，几毫秒的事。而操作系统杀掉一个进程，用户的工作就没了。
- **等待图是现成的。** 锁管理器本来就知道谁在等谁的锁，建图几乎零成本。操作系统要跟踪所有资源的等待关系，开销大得多。

所以数据库通常每隔几百毫秒跑一次死锁检测，发现环就挑**回滚代价最小**的事务杀掉——选谁也是一个策略：按已执行时间、按持有锁数量、按修改行数，各家实现不同。

**而应用代码里真正有效的是「预防」那一行，而且只用一条：统一加锁顺序。** 四个必要条件里，互斥和占有不放都很难破坏（业务逻辑要求的），不可抢占也不好破坏，唯独「循环等待」可以通过约定加锁顺序来消除——**给所有锁编号，永远按升序获取**，这一条简单、零运行时开销，而且能防住绝大多数真实死锁。

## 常见坑

1. 把安全状态当一定不会死锁（正确但要理解前提）
2. Need 算成 Max+Allocation
3. 试分配失败不回滚
4. 混淆死锁预防与避免
5. 忽略请求超过 Need 的情况

## 自测题

> [!QUESTION] 死锁四个必要条件是什么？
> 互斥、占有并等待、不可剥夺、循环等待。

> [!QUESTION] 银行家算法中 Need 如何计算？
> Need = Max - Allocation，表示该进程还需要的资源量。

> [!QUESTION] 安全序列意味着什么？
> 存在一种进程执行顺序，使每个进程都能获得所需资源并完成。

> [!QUESTION] 死锁预防与避免的区别是什么？
> 预防通过破坏必要条件使死锁不可能发生；避免通过分配前检查保持系统安全状态。
