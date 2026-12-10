---
level: 进阶
tags: [经典同步问题, 生产者消费者, 读者写者, 哲学家进餐]
summary: 三类经典同步问题的约束、PV 写法与常见错误，掌握从问题约束推导信号量的思路。
---

# 经典同步问题

> [!ABSTRACT] 一句话版本
> - 生产者—消费者：缓冲区满不能生产，空不能消费；需要互斥与两个同步信号量。
> - 读者—写者：多读可并发，写必须互斥；要注意写者饥饿。
> - 哲学家进餐：既要互斥拿叉子，又要避免死锁与饥饿。

## 一、生产者—消费者

三个信号量：`empty=N`、`full=0`、`mutex=1`。

生产者：`P(empty) → P(mutex) → 放入 → V(mutex) → V(full)`

消费者：`P(full) → P(mutex) → 取出 → V(mutex) → V(empty)`

<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 1：生产者消费者的三个信号量，以及 P 操作顺序颠倒导致死锁">
<text class="th" x="380" y="34" text-anchor="middle">生产者—消费者：三个信号量的分工</text>
<rect class="b2" x="40" y="60" width="210" height="60" rx="9"/>
<text class="tb" x="145" y="80" text-anchor="middle" dominant-baseline="middle">mutex = 1</text>
<text class="ts" x="145" y="102" text-anchor="middle" dominant-baseline="middle">缓冲区互斥</text>
<rect class="b3" x="275" y="60" width="210" height="60" rx="9"/>
<text class="tb" x="380" y="80" text-anchor="middle" dominant-baseline="middle">empty = n</text>
<text class="ts" x="380" y="102" text-anchor="middle" dominant-baseline="middle">还有几个空位</text>
<rect class="b5" x="510" y="60" width="210" height="60" rx="9"/>
<text class="tb" x="615" y="80" text-anchor="middle" dominant-baseline="middle">full = 0</text>
<text class="ts" x="615" y="102" text-anchor="middle" dominant-baseline="middle">已有几个产品</text>
<rect class="bg" x="40" y="132" width="330" height="86" rx="10"/>
<text class="th" x="205" y="152" text-anchor="middle">正确顺序</text>
<text class="tm" x="205" y="176" text-anchor="middle" dominant-baseline="middle">P(empty); P(mutex);</text>
<text class="tm" x="205" y="198" text-anchor="middle" dominant-baseline="middle">V(mutex); V(full);</text>
<rect class="bg" x="390" y="132" width="330" height="86" rx="10"/>
<text class="th" x="555" y="152" text-anchor="middle">颠倒 → 死锁</text>
<text class="tm" x="555" y="176" text-anchor="middle" dominant-baseline="middle">P(mutex); P(empty);</text>
<text class="ta" x="555" y="198" text-anchor="middle" dominant-baseline="middle">占着锁等空位</text>
<text class="ts" x="380" y="238" text-anchor="middle">先同步（empty/full）后互斥（mutex），顺序不能反</text>
</svg>
<figcaption>图 1：互斥信号量一定在最内层——这是所有经典同步题的通用规则</figcaption>
</figure>

三个信号量分工明确：`mutex` 管**互斥**（同一时刻只有一个进程动缓冲区），`empty` 和 `full` 管**同步**（有没有空位可放、有没有产品可取）。

> [!CAUTION] 顺序不能反
> 先 `P(mutex)` 再 `P(empty)`，会在缓冲满时死锁：生产者**拿着锁**去等空位，而空位要消费者取走产品才会有，消费者却拿不到锁。两边互相等，谁都动不了。
> 记一条通用规则：**互斥信号量永远放在最内层**，先同步后互斥。所有经典同步问题都适用，不只是生产者—消费者。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 2：生产者消费者中的三类信号量">
<text class="ts" x="380" y="24" text-anchor="middle">先区分互斥与同步，再写 PV</text>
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
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">P(empty)/P(mutex)</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">缓冲区</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">N 个槽位</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">消费者</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">P(full)/P(mutex)</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">同步</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">empty/full</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">互斥</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">mutex</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">P 顺序错会死锁 · V 顺序通常较自由</text>
</svg>
<figcaption>图 2：生产者消费者中的三类信号量</figcaption>
</figure>

## 二、读者—写者

- 读读允许，读写/写写互斥；
- `rwmutex` 保护写者互斥，`mutex` 保护 readcount；
- 第一个读者 P(rwmutex)，最后一个读者 V(rwmutex)。

写者饥饿可通过「写优先」队列改善。

## 三、哲学家进餐

五支叉子五个信号量初值 1。若每人先拿左再拿右，可能同时拿到左叉形成死锁。

解决：

- 最多允许 4 人同时进餐；
- 按编号顺序拿叉子；
- 只有左右都可用才拿起（原子操作）。

## 四、解题套路

1. 找出共享资源与互斥点；
2. 找出等待条件，设同步信号量；
3. 写 P/V 顺序并检查死锁；
4. 用极端情况验证（缓冲满、全是读者）。

## 例子：写者优先思路

读者写者问题的三种变体，差别全在「谁可以插队」：

**读者优先**（最朴素的写法）：

```c
P(rmutex);
  if (++readcount == 1) P(wmutex);   // 第一个读者锁住写者
V(rmutex);
  ... 读 ...
P(rmutex);
  if (--readcount == 0) V(wmutex);   // 最后一个读者放行
V(rmutex);
```

问题：**只要读者源源不断，`readcount` 永远不为 0，写者饿死。** 一个读多写少的系统里，写操作可能几分钟都排不上。

**写者优先**：加一个「有写者在等」的标志，新来的读者看到它就先排队，不再抢在等待中的写者前面。

```text
效果：写者最多等当前这批正在读的读者结束
代价：读者的平均等待时间上升
```

**公平（读写都不饿死）**：加一个 FIFO 队列，按到达顺序放行，只是连续的读者可以合并成一批并发进入。

三者对照：

| 变体 | 读者等待 | 写者等待 | 谁会饿死 |
| --- | --- | --- | --- |
| 读者优先 | 最短 | **可能无限** | 写者 |
| 写者优先 | 变长 | 有上限 | 可能是读者 |
| 公平 | 中等 | 有上限 | 都不会 |

**实际系统几乎都选第三种。** 因为前两种的「饿死」不是理论问题——读多写少的缓存系统里，读者优先的写者真的会被饿到超时；而写频繁的场景下，写者优先又会让读延迟不可控。

Java 的 `ReentrantReadWriteLock` 默认是非公平的（吞吐高），但提供公平模式；数据库的行锁几乎都是公平排队的——**越是不能容忍长尾的场景，越要选公平**。

## 深化：写者优先的代价

- 写优先能减少写者饥饿，但可能降低读者并发度。
- 公平性设计要明确写在题目假设里。
- 读者—写者问题没有唯一正确写法，关键是满足约束。

> [!TIP] 验证很重要
> 用「缓冲满/空」「第一个读者/最后一个读者」等边界场景检查代码。

## 进阶：从 PV 到高级同步

同步原语有一条很清楚的抽象阶梯，越往上越难用错：

<figure class="fig">
<svg viewBox="0 0 760 266" class="dg" role="img" aria-label="图 3：同步原语从信号量到并发容器的抽象层级">
<text class="th" x="380" y="28" text-anchor="middle">越往上越难用错，也越不灵活</text>
<rect class="b1" x="120" y="56" width="520" height="40" rx="9"/>
<text class="ts" x="380" y="76" text-anchor="middle" dominant-baseline="middle">并发容器与通道：队列、映射、CSP 风格的通信</text>
<rect class="b2" x="120" y="102" width="520" height="40" rx="9"/>
<text class="ts" x="380" y="122" text-anchor="middle" dominant-baseline="middle">管程：锁与条件变量绑在一起，进入即持锁</text>
<rect class="b3" x="120" y="148" width="520" height="40" rx="9"/>
<text class="ts" x="380" y="168" text-anchor="middle" dominant-baseline="middle">信号量：一个计数器加 P 和 V 两个操作</text>
<rect class="b4" x="120" y="194" width="520" height="40" rx="9"/>
<text class="ts" x="380" y="214" text-anchor="middle" dominant-baseline="middle">原子指令与内存屏障：硬件提供的最小保证</text>
<text class="ta" x="380" y="254" text-anchor="middle">往下一层能表达更多，但出错的方式也多一个量级</text>
</svg>
<figcaption>图 3：业务代码应该停在最上面那一层，往下每一层都要有明确理由</figcaption>
</figure>

每往下一层，多出来的出错方式是具体的：

```text
并发容器   → 基本不会错，接口本身就是线程安全的
管程       → 可能错：忘了用 while 检查谓词、在持锁时阻塞
信号量     → 多一类错：P 和 V 的顺序、配对、漏掉一个 V
原子与屏障 → 再多一类：内存序选错、ABA 问题、活锁
```

所以选型的默认顺序应该是**从上往下**，而不是反过来：

- 能用并发队列解决的生产者消费者，就别自己拿信号量拼——前面那个顺序死锁的例子，用 `BlockingQueue` 根本不会发生。
- 需要表达复合条件时，用管程（锁 + 条件变量）。
- 只有在性能剖析**确实指向锁竞争**、而且改不了数据结构时，才考虑无锁。

**最后这一条值得强调**：无锁不等于更快。竞争不激烈时，一把普通互斥锁的开销只有几十纳秒，比无锁结构的重试循环还便宜；无锁真正的优势是在高竞争下不会有线程被挂起，以及没有优先级反转——**这两条才是选它的理由，而不是「听起来更快」**。

## 常见坑

1. 生产者先 P(mutex) 再 P(empty)
2. 读 count 不加锁
3. 哲学家都先拿左叉
4. 忘记 V 操作
5. 把同步信号量当初值 1

## 自测题

> [!QUESTION] 生产者消费者需要哪些信号量？
> empty（空槽数，初值 N）、full（满槽数，初值 0）与 mutex（互斥，初值 1）。

> [!QUESTION] 为什么生产者不能先 P(mutex)？
> 缓冲区满时生产者持锁等待 empty，消费者无法进入取数释放 empty，形成死锁。

> [!QUESTION] 读者—写者问题的主要约束是什么？
> 多个读者可同时读；写者必须互斥；读者与写者不能同时访问。

> [!QUESTION] 哲学家进餐如何避免死锁？
> 限制同时进餐人数、按编号顺序拿叉子，或用原子操作保证左右叉同时可用。
