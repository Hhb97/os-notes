---
level: 进阶
tags: [实时调度, EDF, RMS, 多核调度, 负载均衡]
summary: 实时调度的硬性时限、EDF 与 RMS，以及多核环境下的负载均衡与亲和性。
---

# 实时与多处理器调度

> [!ABSTRACT] 一句话版本
> - 实时调度关心「能否在截止期前完成」，比平均性能更重要。
> - EDF 优先调度截止期最近的任务；RMS 优先调度周期最短的任务。
> - 多核调度要兼顾负载均衡、缓存亲和性与同步开销。

## 一、实时任务特征

- 周期 T：任务每隔 T 到达；
- 执行时间 C：最坏情况执行时间；
- 截止期 D：必须完成的时刻；
- 利用率 U = C / T。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：实时与多核调度的关注点">
<text class="ts" x="380" y="24" text-anchor="middle">实时看截止期，多核看平衡与亲和</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">实时任务</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">周期/截止期</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">EDF/RMS</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">选择任务</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">多核</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">负载/亲和</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">同步</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">优先级继承</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">结果</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">满足时限</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">EDF 动态 · RMS 静态 · 优先级继承防反转</text>
</svg>
<figcaption>图 1：实时与多核调度的关注点</figcaption>
</figure>

## 二、EDF 与 RMS

**EDF（最早截止期优先）**：动态优先级，截止期越近越优先。单核上可调度条件：`Σ U_i ≤ 1`。

**RMS（速率单调）**：静态优先级，周期越短优先级越高。可调度充分条件：`Σ U_i ≤ n(2^(1/n)-1)`。

<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 2：RMS 按周期静态定优先级，EDF 按截止期动态定优先级">
<text class="th" x="380" y="34" text-anchor="middle">EDF 与 RMS：优先级按什么定</text>
<rect class="bg" x="40" y="56" width="330" height="110" rx="10"/>
<text class="th" x="205" y="76" text-anchor="middle">RMS 静态</text>
<rect class="b2" x="60" y="90" width="290" height="30" rx="7"/>
<text class="ts" x="205" y="105" text-anchor="middle" dominant-baseline="middle">周期越短，优先级越高</text>
<rect class="b2" x="60" y="128" width="290" height="30" rx="7"/>
<text class="ts" x="205" y="143" text-anchor="middle" dominant-baseline="middle">优先级固定不变</text>
<rect class="bg" x="390" y="56" width="330" height="110" rx="10"/>
<text class="th" x="555" y="76" text-anchor="middle">EDF 动态</text>
<rect class="b3" x="410" y="90" width="290" height="30" rx="7"/>
<text class="ts" x="555" y="105" text-anchor="middle" dominant-baseline="middle">截止期越近，优先级越高</text>
<rect class="b3" x="410" y="128" width="290" height="30" rx="7"/>
<text class="ts" x="555" y="143" text-anchor="middle" dominant-baseline="middle">每次调度重新判断</text>
<rect class="bg" x="40" y="178" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="196" text-anchor="middle" dominant-baseline="middle">RMS 实现简单、可预测，但 CPU 利用率上限约 69%</text>
<text class="ts" x="380" y="216" text-anchor="middle" dominant-baseline="middle">EDF 理论上能到 100%，代价是实现复杂、过载时行为难预测</text>
</svg>
<figcaption>图 2：静态优先级换可预测性，动态优先级换利用率</figcaption>
</figure>

两者的根本差别是**优先级按什么定**：RMS 按周期（任务一确定就固定不变），EDF 按当前截止期（每次调度都重新算）。

RMS 的可调度上限 `n(2^(1/n)-1)` 在 n 很大时趋近 **ln2 ≈ 0.69**，也就是 CPU 利用率超过约 69% 就不保证能调度；EDF 理论上能到 100%。

> [!NOTE] 利用率高不等于更该选 EDF
> RMS 的价值在**可预测**：优先级固定，行为好分析，过载时也是低优先级任务先失效。EDF 过载时的表现则比较糟——截止期临近的任务互相抢占，可能导致大批任务同时错过。所以安全关键系统常用 RMS。

## 三、多核调度

- **负载平衡**：把任务分到空闲核；
- **缓存亲和**：尽量让任务留在原核，减少 Cache 失效；
- **NUMA 感知**：优先访问本地内存。

平衡与亲和相互矛盾，需要折中。

## 四、优先级反转

低优先级任务持有高优先级任务需要的锁，中优先级任务抢占低任务，导致高任务被间接阻塞。

解决：优先级继承或优先级天花板协议。

## 例子：利用率判断

```text
三个周期任务：C1=1,T1=4; C2=2,T2=6; C3=2,T3=8
总利用率 U = 1/4 + 2/6 + 2/8 ≈ 0.92

EDF：U ≤ 1 → 可调度
RMS：n=3, 上界 = 3×(2^(1/3)-1) ≈ 0.78
     U=0.92 > 0.78 → 充分条件不满足（不代表一定不可调度）
```

## 深化：硬实时与软实时

- 硬实时错过截止期会导致严重后果（如刹车控制）。
- 软实时偶尔超时只降低体验（如视频播放）。
- 硬实时要做最坏情况分析，不能只看平均。

> [!TIP] 多核不是线性加速
> 同步、缓存一致性与内存带宽会限制扩展。

## 进阶：可调度性分析

RMS 的公式是**充分条件**：满足就一定可调度，不满足仍需精确分析。

精确分析要检查每个任务的响应时间：

```text
R_i = C_i + Σ ceil(R_i / T_j) × C_j   (j 优先级高于 i)
```

若所有 `R_i ≤ D_i`，则任务集可调度。这是硬实时系统验证的基础。

## 常见坑

1. 用平均执行时间做实时分析
2. EDF 与 RMS 混淆
3. 多核只追求负载均衡
4. 忽略优先级反转
5. 认为 CPU 核数加倍性能加倍

## 自测题

> [!QUESTION] 实时任务的主要参数有哪些？
> 周期 T、最坏执行时间 C、截止期 D 与利用率 U=C/T。

> [!QUESTION] EDF 与 RMS 的区别是什么？
> EDF 按截止期动态选择，利用率上限高；RMS 按周期静态定优先级，实现简单。

> [!QUESTION] 什么是优先级反转？
> 高优先级任务等待低优先级任务持有的锁，被中优先级任务间接阻塞。

> [!QUESTION] 多核调度的两个主要矛盾是什么？
> 负载均衡与缓存亲和/NUMA 本地性之间的权衡。
