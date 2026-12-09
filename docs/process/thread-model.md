---
level: 进阶
tags: [线程模型, 用户级线程, 内核级线程, 线程池]
summary: 用户级与内核级线程模型、多对一与一对一映射，以及线程池为什么能降低创建销毁开销。
---

# 线程模型与实现

> [!ABSTRACT] 一句话版本
> - 线程可以在用户态管理（ULT），也可以由内核管理（KLT）。
> - ULT 切换快但一个阻塞会阻塞整个进程；KLT 阻塞独立但切换要陷入内核。
> - 现代系统多用混合模型与线程池，避免频繁创建销毁。

## 一、三种映射

| 模型 | 映射 | 优点 | 缺点 |
| --- | --- | --- | --- |
| 多对一 | 多个 ULT → 一个 KLT | 切换快 | 一个阻塞全阻塞 |
| 一对一 | 一个 ULT → 一个 KLT | 阻塞独立 | 创建/切换成本高 |
| 多对多 | 多个 ULT → 多个 KLT | 折中 | 调度复杂 |

<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：多对一、一对一与多对多三种线程映射模型">
<text class="th" x="380" y="34" text-anchor="middle">三种线程模型：ULT 和 KLT 怎么对应</text>
<rect class="bg" x="40" y="56" width="220" height="150" rx="10"/>
<text class="th" x="150" y="76" text-anchor="middle">多对一</text>
<rect class="b2" x="60" y="90" width="180" height="24" rx="6"/>
<text class="ts" x="150" y="102" text-anchor="middle" dominant-baseline="middle">ULT ULT ULT</text>
<line class="la" x1="150" y1="114" x2="150" y2="132" marker-end="url(#arr-a)"/>
<rect class="b3" x="90" y="134" width="120" height="24" rx="6"/>
<text class="ts" x="150" y="146" text-anchor="middle" dominant-baseline="middle">1 个 KLT</text>
<text class="ta" x="150" y="174" text-anchor="middle">一个阻塞全阻塞</text>
<text class="ts" x="150" y="194" text-anchor="middle">用不了多核</text>
<rect class="bg" x="270" y="56" width="220" height="150" rx="10"/>
<text class="th" x="380" y="76" text-anchor="middle">一对一</text>
<rect class="b2" x="290" y="90" width="180" height="24" rx="6"/>
<text class="ts" x="380" y="102" text-anchor="middle" dominant-baseline="middle">ULT ULT ULT</text>
<line class="la" x1="330" y1="114" x2="330" y2="132" marker-end="url(#arr-a)"/>
<line class="la" x1="380" y1="114" x2="380" y2="132" marker-end="url(#arr-a)"/>
<line class="la" x1="430" y1="114" x2="430" y2="132" marker-end="url(#arr-a)"/>
<rect class="b3" x="290" y="134" width="180" height="24" rx="6"/>
<text class="ts" x="380" y="146" text-anchor="middle" dominant-baseline="middle">KLT KLT KLT</text>
<text class="ta" x="380" y="174" text-anchor="middle">阻塞互不影响</text>
<text class="ts" x="380" y="194" text-anchor="middle">创建开销大</text>
<rect class="bg" x="500" y="56" width="220" height="150" rx="10"/>
<text class="th" x="610" y="76" text-anchor="middle">多对多</text>
<rect class="b2" x="520" y="90" width="180" height="24" rx="6"/>
<text class="ts" x="610" y="102" text-anchor="middle" dominant-baseline="middle">ULT × n</text>
<line class="la" x1="610" y1="114" x2="610" y2="132" marker-end="url(#arr-a)"/>
<rect class="b3" x="545" y="134" width="130" height="24" rx="6"/>
<text class="ts" x="610" y="146" text-anchor="middle" dominant-baseline="middle">KLT × m</text>
<text class="ta" x="610" y="174" text-anchor="middle">折中方案</text>
<text class="ts" x="610" y="194" text-anchor="middle">调度复杂</text>
<rect class="bg" x="40" y="216" width="680" height="30" rx="9"/>
<text class="ts" x="380" y="231" text-anchor="middle" dominant-baseline="middle">现代主流是一对一（Linux NPTL、Windows），多对多实现复杂已少见</text>
</svg>
<figcaption>图 2：映射关系决定了"一个线程阻塞会不会拖住别人"</figcaption>
</figure>

**映射关系决定的核心问题是：一个线程阻塞会不会拖住别人。** 内核的调度单位是 KLT，多对一模型下内核只看到一个 KLT，任何一个用户线程发起阻塞系统调用，整个进程都停住。

现代主流是**一对一**（Linux NPTL、Windows）：每个用户线程对应一个内核线程，阻塞互不影响、能用上多核，代价是创建和切换成本更高。多对多理论上最优，但调度实现过于复杂，实际系统已很少采用。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：多对多线程模型，用户态运行时把协程映射到内核线程">
<text class="ts" x="380" y="24" text-anchor="middle">线程模型决定「谁负责调度」</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="125" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="275" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="425" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="575" y="66" width="125" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="275" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="250" y1="88" x2="425" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="425" y1="88" x2="575" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">ULT 1</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">用户态调度</text>
<text class="ts" x="187" y="79" text-anchor="middle" dominant-baseline="middle">ULT 2</text>
<text class="ts" x="187" y="98" text-anchor="middle" dominant-baseline="middle">用户态调度</text>
<text class="ts" x="337" y="79" text-anchor="middle" dominant-baseline="middle">运行时</text>
<text class="ts" x="337" y="98" text-anchor="middle" dominant-baseline="middle">映射/调度</text>
<text class="ts" x="487" y="79" text-anchor="middle" dominant-baseline="middle">KLT 1</text>
<text class="ts" x="487" y="98" text-anchor="middle" dominant-baseline="middle">内核调度</text>
<text class="ts" x="637" y="79" text-anchor="middle" dominant-baseline="middle">KLT 2</text>
<text class="ts" x="637" y="98" text-anchor="middle" dominant-baseline="middle">内核调度</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">ULT 快但阻塞敏感 · KLT 稳但成本高 · 混合最常见</text>
</svg>
<figcaption>图 1：多对多线程模型，用户态运行时把协程映射到内核线程</figcaption>
</figure>

## 二、ULT 的问题

内核看不到 ULT，因此：

- 用户线程的阻塞系统调用会阻塞整个进程；
- 不能利用多核并行（除非绑定多个 KLT）；
- 调度器无法对单个 ULT 做优先级调度。

## 三、线程池

预先创建若干工作线程，任务提交到队列由池内线程处理。

收益：

- 避免频繁创建/销毁线程；
- 限制并发度，防止资源耗尽；
- 便于复用与监控。

> [!NOTE] 池大小怎么定
> CPU 密集约等于核心数；I/O 密集可更大，但要结合下游容量。

## 四、协程

协程是用户态更轻的执行单元，由程序自己调度，切换不涉及内核。

适合大量 I/O 等待场景，但要求运行时处理阻塞操作，否则会卡住整个线程。

## 例子：线程池参数

```text
CPU 密集：线程数 ≈ CPU 核心数
I/O 密集：线程数 ≈ 核心数 × (1 + 等待时间/计算时间)
队列容量：有界队列，防止任务无限堆积
拒绝策略：超时、丢弃或降级，明确写清
```

## 深化：协程不是线程

- 协程切换由程序控制，通常不涉及内核。
- 协程栈更小，切换成本更低。
- 阻塞式 I/O 会拖垮整个线程，需异步运行时支持。

> [!TIP] 线程池不是越多越好
> 线程过多会增加切换与内存开销，反而降低吞吐。

## 进阶：上下文切换的真实成本

线程切换不止保存寄存器，还可能引发：

- TLB 条目失效；
- Cache 局部性下降；
- 内核态陷入与调度器开销。

因此「线程数 = 核心数」常是 CPU 密集任务的起点，而不是越多越好。

## 常见坑

1. 认为 ULT 可利用多核（一对一才可以）
2. 线程池无限增大
3. 协程里调用阻塞 IO
4. 混淆 ULT 与 KLT 的调度者
5. 一对一模型下忽略创建成本

## 自测题

> [!QUESTION] 多对一线程模型的问题是什么？
> 一个用户线程阻塞会导致整个进程阻塞，且无法利用多核。

> [!QUESTION] 线程池的主要收益是什么？
> 复用线程、限制并发度、减少创建销毁开销并便于监控。

> [!QUESTION] 协程为什么更轻？
> 协程在用户态调度，栈小、切换不涉及内核；但需要运行时避免阻塞。

> [!QUESTION] 一对一模型的优缺点是什么？
> 阻塞独立、可利用多核；但线程创建与切换需要内核参与，成本较高。
