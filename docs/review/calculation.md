---
level: 进阶
tags: [计算题, 公式, 操作系统, 复习]
summary: 操作系统高频计算题汇总：调度指标、页面置换、地址转换、磁盘时间与银行家算法。
---

# 操作系统计算题汇总

> [!ABSTRACT] 一句话版本
> - 计算题靠三件事：画图表、写公式、标单位。
> - 本页汇总调度、内存、文件与死锁四大类公式。
> - 复习时先默写公式，再用典型序列验算。

## 一、调度

```text
周转时间 = 完成时刻 - 到达时刻
等待时间 = 周转时间 - 服务时间
带权周转 = 周转 / 服务
响应比 = (等待 + 服务) / 服务
```

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：四大类计算题">
<text class="ts" x="380" y="24" text-anchor="middle">公式是工具，图表是证据</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">调度</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">甘特图</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">内存</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">页表/置换</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">文件</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">分配/磁盘</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">死锁</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">银行家</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">检查</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">单位/步骤</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">先模拟再统计 · 不要跳步</text>
</svg>
<figcaption>图 1：四大类计算题</figcaption>
</figure>

## 二、内存

```text
页号 = 逻辑地址 / 页大小；偏移 = 逻辑地址 % 页大小
物理地址 = 页框号×页大小 + 偏移
EMAT = h×(TLB+访存) + (1-h)×(TLB+页表+访存)
缺页率 = 缺页次数 / 访问次数
```

## 三、文件与磁盘

```text
磁盘访问 = 寻道 + 旋转 + 传输
旋转延迟 ≈ (60/转速)/2
位示图大小 = 块数 / 8 字节
索引最大文件 = 地址数 × 块大小
```

## 四、死锁

```text
Need = Max - Allocation
Request ≤ Need 且 Request ≤ Available
试分配后存在安全序列 → 状态安全
```

<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：四类计算题各自的核心公式速查">
<text class="th" x="380" y="34" text-anchor="middle">四类计算题，各记一组公式</text>
<rect class="b1" x="40" y="56" width="330" height="80" rx="9"/>
<text class="th" x="205" y="76" text-anchor="middle">调度</text>
<text class="tm" x="205" y="100" text-anchor="middle" dominant-baseline="middle">周转 = 完成 - 到达</text>
<text class="tm" x="205" y="122" text-anchor="middle" dominant-baseline="middle">等待 = 周转 - 服务</text>
<rect class="b2" x="390" y="56" width="330" height="80" rx="9"/>
<text class="th" x="555" y="76" text-anchor="middle">内存</text>
<text class="tm" x="555" y="100" text-anchor="middle" dominant-baseline="middle">页号 = 地址 / 页大小</text>
<text class="tm" x="555" y="122" text-anchor="middle" dominant-baseline="middle">物理址 = 页框×页大小 + 偏移</text>
<rect class="b3" x="40" y="146" width="330" height="80" rx="9"/>
<text class="th" x="205" y="166" text-anchor="middle">文件与磁盘</text>
<text class="tm" x="205" y="190" text-anchor="middle" dominant-baseline="middle">访问 = 寻道+旋转+传输</text>
<text class="tm" x="205" y="212" text-anchor="middle" dominant-baseline="middle">旋转 ≈ (60/转速)/2</text>
<rect class="b5" x="390" y="146" width="330" height="80" rx="9"/>
<text class="th" x="555" y="166" text-anchor="middle">死锁</text>
<text class="tm" x="555" y="190" text-anchor="middle" dominant-baseline="middle">Need = Max - Allocation</text>
<text class="tm" x="555" y="212" text-anchor="middle" dominant-baseline="middle">试分配后找安全序列</text>
<text class="ts" x="380" y="242" text-anchor="middle">拿到题先判断属于哪一类，再套对应公式</text>
</svg>
<figcaption>图 2：公式本身不多，难在"这道题属于哪一类"</figcaption>
</figure>

公式本身都不多，**难点在于判断这道题属于哪一类**。看到"到达时间、服务时间"就是调度；看到"页大小、逻辑地址"就是内存；看到"转速、磁道"就是磁盘；看到 Max / Allocation 就是死锁。

判断对了，剩下的只是代数。

## 例子：综合题

一道把调度、内存、I/O 串起来的题：

> 某系统页大小 4 KB、TLB 命中率 95%、TLB 1 ns、访存 100 ns、两级页表、缺页率 0.001、缺页处理 5 ms。某进程执行 1000 万条指令，平均每条访存 1.2 次。求执行时间（忽略 CPU 本身的执行时间）。

**第一步，算一次访存的有效时间：**

```text
TLB 命中        ： 1 + 100            = 101 ns      概率 0.95
TLB 未命中不缺页 ： 1 + 200 + 100      = 301 ns      概率 0.049
缺页            ： 5 ms = 5,000,000 ns             概率 0.001

EMAT = 0.95 × 101 + 0.049 × 301 + 0.001 × 5,000,000
     = 95.95 + 14.75 + 5000
     = 5110.7 ns
```

**第二步，算总时间：**

```text
总访存次数 = 1e7 × 1.2 = 1.2e7 次
总时间     = 1.2e7 × 5110.7 ns ≈ 61.3 秒
```

**第三步，看时间花在哪：**

```text
TLB 命中那部分    95.95 / 5110.7 =  1.9%
页表遍历那部分    14.75 / 5110.7 =  0.3%
缺页那部分        5000  / 5110.7 = 97.8%
```

**千分之一的缺页率吃掉了 98% 的时间。**

把缺页率降到万分之一（比如多给点物理内存）：

```text
EMAT = 0.95×101 + 0.0499×301 + 0.0001×5e6 = 95.95 + 15.02 + 500 = 611 ns
总时间 = 1.2e7 × 611 ns ≈ 7.3 秒        快了 8.4 倍
```

**而如果去优化 TLB 命中率（95% → 99%），EMAT 只从 5110.7 降到 5098，快 0.2%。**

这就是这类综合题真正要考的：**不是会不会套公式，是能不能看出哪一项在主导**。

## 深化：考场策略

- 调度题画甘特图，置换题画页框变化表。
- 地址转换先写出页号与偏移的二进制位划分。
- 银行家算法每次试分配都要能回滚。

> [!TIP] 错题本
> 把因单位或概念混淆做错的题单独标记。

## 进阶：从计算到机制

每个公式都该能从机制推出来，推不出来说明只是背下来了：

<figure class="fig">
<svg viewBox="0 0 760 264" class="dg" role="img" aria-label="图 3：常用公式与它们背后机制的对应">
<text class="th" x="380" y="28" text-anchor="middle">公式是机制的记账方式</text>
<rect class="b1" x="40" y="62" width="250" height="36" rx="8"/>
<text class="ts" x="165" y="80" text-anchor="middle" dominant-baseline="middle">有效访存时间 EMAT</text>
<text class="ta" x="310" y="85">三条路径各自的概率乘耗时</text>
<rect class="b2" x="40" y="108" width="250" height="36" rx="8"/>
<text class="ts" x="165" y="126" text-anchor="middle" dominant-baseline="middle">周转时间与等待时间</text>
<text class="ta" x="310" y="131">完成减到达，再减掉真正在跑的那段</text>
<rect class="b3" x="40" y="154" width="250" height="36" rx="8"/>
<text class="ts" x="165" y="172" text-anchor="middle" dominant-baseline="middle">线程数 = 核数乘以某个系数</text>
<text class="ta" x="310" y="177">等待时间占比越高，要越多线程喂饱核</text>
<rect class="b5" x="40" y="200" width="250" height="36" rx="8"/>
<text class="ts" x="165" y="218" text-anchor="middle" dominant-baseline="middle">RMS 利用率上界</text>
<text class="ta" x="310" y="223">最坏周期组合下，低优先级还能挤进去多少</text>
<text class="ta" x="380" y="256" text-anchor="middle">能从右边推出左边，题目怎么变形都不怕</text>
</svg>
<figcaption>图 3：右边那一列是左边的来源，不是对它的注解</figcaption>
</figure>

检验的办法是**改一个条件，看能不能解释结果怎么变**：

```text
如果页表变成四级，EMAT 公式怎么改？
  → 未命中那一项从 1 + 200 + 100 变成 1 + 400 + 100
    因为「遍历页表」这一步的次数就是层级数

如果调度改成抢占式 SJF，等待时间怎么变？
  → 短作业的等待变短，长作业变长，平均值下降
    因为抢占让短作业不必等长作业跑完

如果任务周期全是整数倍，RMS 上界还成立吗？
  → 成立，但很保守，实际可以接近 100%
    因为那个界是按最坏周期组合算的
```

**三个都能答上来，说明公式确实是从机制里长出来的。** 答不上来的那个，回去把对应的那一节重看——比把公式再抄十遍有用得多。

考场上还有一个很实际的用法：**算完先看数量级对不对**。EMAT 算出来 5000 ns，比单次访存 100 ns 大 50 倍，这合理吗？合理——因为有千分之一的缺页，而缺页是 5 毫秒。能做这一步自检，就能挡住大部分低级计算错误。

## 常见坑

1. 把周转当等待
2. 页号偏移混算
3. 旋转延迟算整圈
4. 银行家不检查 Request ≤ Need
5. 缺页率分母用页框数

## 自测题

> [!QUESTION] 周转时间与等待时间的关系是什么？
> 等待时间 = 周转时间 - 服务时间。

> [!QUESTION] 分页地址转换中偏移如何处理？
> 页内偏移保持不变，只把页号换成页框号。

> [!QUESTION] 7200 RPM 磁盘平均旋转延迟是多少？
> 约 4.17 ms，即转半圈的时间。

> [!QUESTION] 银行家算法中 Need 如何计算？
> Need = Max - Allocation。
