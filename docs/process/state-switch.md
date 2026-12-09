---
level: 进阶
tags: [进程状态, 上下文切换, 阻塞, 唤醒]
summary: 进程五状态模型、状态转换原因与上下文切换步骤，理解阻塞与唤醒如何驱动调度。
---

# 进程状态与上下文切换

> [!ABSTRACT] 一句话版本
> - 经典五状态：新建、就绪、运行、阻塞、终止。
> - 运行态进程时间片用完回就绪；等待事件进入阻塞；事件发生被唤醒回就绪。
> - 上下文切换要保存当前进程现场并恢复下一个进程现场，是纯开销。

## 一、状态转换

| 转换 | 原因 |
| --- | --- |
| 就绪→运行 | 被调度器选中 |
| 运行→就绪 | 时间片到 / 更高优先级抢占 |
| 运行→阻塞 | 等待 I/O、锁、sleep |
| 阻塞→就绪 | 等待事件发生 |
| 运行→终止 | 正常结束或异常 |

<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：进程五状态转换图">
<text class="th" x="380" y="34" text-anchor="middle">五状态转换：只有「运行」能直接进入阻塞</text>
<rect class="b1" x="40" y="110" width="110" height="44" rx="9"/>
<text class="tb" x="95" y="132" text-anchor="middle" dominant-baseline="middle">新建</text>
<text class="ts" x="180" y="100" text-anchor="middle">创建</text>
<line class="l" x1="150" y1="132" x2="210" y2="132" marker-end="url(#arr)"/>
<rect class="b2" x="210" y="110" width="110" height="44" rx="9"/>
<text class="tb" x="265" y="132" text-anchor="middle" dominant-baseline="middle">就绪</text>
<text class="ts" x="355" y="112" text-anchor="middle">调度</text>
<line class="la" x1="320" y1="124" x2="390" y2="124" marker-end="url(#arr-a)"/>
<text class="ts" x="355" y="164" text-anchor="middle">时间片到</text>
<line class="l" x1="390" y1="142" x2="320" y2="142" marker-end="url(#arr)"/>
<rect class="b3" x="390" y="110" width="110" height="44" rx="9"/>
<text class="tb" x="445" y="132" text-anchor="middle" dominant-baseline="middle">运行</text>
<text class="ts" x="480" y="182" text-anchor="middle">等 I/O</text>
<line class="l" x1="430" y1="154" x2="400" y2="190" marker-end="url(#arr)"/>
<rect class="b5" x="300" y="190" width="130" height="44" rx="9"/>
<text class="tb" x="365" y="212" text-anchor="middle" dominant-baseline="middle">阻塞</text>
<text class="ts" x="210" y="186" text-anchor="middle">事件到达</text>
<line class="la" x1="300" y1="205" x2="250" y2="154" marker-end="url(#arr-a)"/>
<text class="ts" x="535" y="120" text-anchor="middle">结束</text>
<line class="l" x1="500" y1="132" x2="570" y2="132" marker-end="url(#arr)"/>
<rect class="b1" x="570" y="110" width="110" height="44" rx="9"/>
<text class="tb" x="625" y="132" text-anchor="middle" dominant-baseline="middle">终止</text>
<rect class="bg" x="40" y="222" width="680" height="26" rx="9"/>
<text class="ts" x="380" y="235" text-anchor="middle" dominant-baseline="middle">就绪和阻塞都不占 CPU，区别是就绪「等 CPU」、阻塞「等事件」</text>
</svg>
<figcaption>图 2：阻塞态不能直接回到运行态，必须先经过就绪——这是常考点</figcaption>
</figure>

> [!CAUTION] 阻塞不能直接回到运行
> 这是最常考的一条：事件到达后进程进入的是**就绪**态，还要再被调度器选中才能运行。"阻塞 → 运行"这条边不存在。
> 另外注意：就绪和阻塞**都不占 CPU**，区别在于就绪是「等 CPU」（条件已满足），阻塞是「等事件」（条件还没满足），给它再多 CPU 也跑不了。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：进程五状态模型主干">
<text class="ts" x="380" y="24" text-anchor="middle">阻塞态是主动让出 CPU，就绪态是等着被调度</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="575" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">新建</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">创建</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">就绪</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">等待调度</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">运行</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">占用CPU</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">阻塞</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">等待事件</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">终止</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">回收资源</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">切换有成本 · 唤醒不直接上运行态</text>
</svg>
<figcaption>图 1：进程五状态模型主干</figcaption>
</figure>

## 二、切换步骤

1. 保存当前进程 PC、寄存器与状态到 PCB；
2. 更新 PCB 状态；
3. 选择下一个进程；
4. 恢复其 PCB 上下文与页表；
5. 跳转到其 PC 继续执行。

## 三、何时发生切换

- 时间片耗尽；
- 进程阻塞；
- 高优先级进程就绪（抢占）；
- 中断返回后发现需要重新调度。

> [!WARNING] 切换不是免费的
> 保存/恢复上下文、TLB 刷新与缓存失效都会带来开销。

## 四、挂起状态

为应对内存不足，OS 可把进程换出到磁盘，形成挂起就绪/挂起阻塞状态。这是虚拟存储与进程管理交叉点。

## 例子：一段状态变化

```text
进程 P：
新建 → 就绪 → 运行 → 阻塞（read 磁盘）
                     ↑        ↓
                     └── 就绪 ← 磁盘中断唤醒
→ 运行 → 终止
```

## 深化：唤醒不等于运行

- 阻塞进程被唤醒后先进入就绪队列，等待调度器选中。
- 唤醒丢失是常见 bug：事件发生在 wait 之前，进程永远阻塞。
- 条件变量必须配合互斥锁检查条件。

> [!TIP] 上下文与切换
> 上下文是「状态快照」，切换是「保存+恢复」的动作。

## 进阶：切换成本与调度粒度

切换太频繁会浪费 CPU，太稀疏会降低响应性。时间片选择要权衡：

- 时间片小：响应快，但切换开销占比高；
- 时间片大：吞吐好，但交互延迟上升。

这也是 [调度算法](#/scheduling/algorithms) 中 RR 时间片选择的核心问题。

## 常见坑

1. 把唤醒当立即运行
2. 阻塞进程仍占 CPU
3. 忽略切换开销
4. 时间片到进入阻塞
5. 混淆挂起与阻塞

## 自测题

> [!QUESTION] 进程五状态是什么？
> 新建、就绪、运行、阻塞、终止。

> [!QUESTION] 运行态进程等待 I/O 时进入什么状态？
> 阻塞态；I/O 完成后先回就绪态，再由调度器决定是否运行。

> [!QUESTION] 上下文切换包含哪些主要步骤？
> 保存当前现场与状态、选择新进程、恢复其上下文与页表并跳转执行。

> [!QUESTION] 为什么唤醒丢失会发生？
> 事件发生在进程进入等待之前，之后没人再通知；应在锁内检查条件后再等待。
