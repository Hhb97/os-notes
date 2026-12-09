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
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：资源分配图中进程与资源构成的环形等待">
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
<figcaption>图 2：画出资源分配图，循环等待就从抽象条件变成看得见的环</figcaption>
</figure>

四个条件里最直观的是**循环等待**——画出资源分配图，它就从抽象条件变成一个看得见的环。

> [!TIP] 记忆法
> 「互、占、不、环」四个字，破坏任一条件就不会死锁。
> 注意有环不一定死锁：**每类资源只有一个实例时，有环就是死锁**；若某类资源有多个实例，环只是必要条件，还要看能不能找到安全序列。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：银行家算法的请求检查流程">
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
<figcaption>图 1：银行家算法的请求检查流程</figcaption>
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

```text
Available = (2,1,0)
P1 Need=(1,0,0) Alloc=(1,0,1)
P2 Need=(0,1,1) Alloc=(0,1,0)

Work=(2,1,0) → P1 可完成 → Work=(3,1,1)
             → P2 可完成 → Work=(3,2,1)
安全序列 <P1,P2>，状态安全。
```

## 深化：银行家的限制

- 需要事先声明最大资源需求，现实中常难以准确知道。
- 只考虑资源数量，不考虑进程优先级与时间约束。
- 开销随进程与资源类型数量增长。

> [!TIP] 死锁与饥饿不同
> 死锁是互相等待无法推进；饥饿是长期得不到资源但系统仍在运行。

## 进阶：实际系统的选择

现代通用操作系统通常不做完整银行家算法，因为最大需求难以预知且开销高。

常见做法：

- 资源有序分配破坏循环等待；
- 超时与重试打破死锁；
- 检测后重启服务或撤销事务；
- 数据库用 wait-for graph 检测死锁。

理解银行家算法的价值在于掌握「安全状态」这一思想。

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
