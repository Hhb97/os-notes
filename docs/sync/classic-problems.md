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
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：生产者消费者的三个信号量，以及 P 操作顺序颠倒导致死锁">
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
<figcaption>图 2：互斥信号量一定在最内层——这是所有经典同步题的通用规则</figcaption>
</figure>

三个信号量分工明确：`mutex` 管**互斥**（同一时刻只有一个进程动缓冲区），`empty` 和 `full` 管**同步**（有没有空位可放、有没有产品可取）。

> [!CAUTION] 顺序不能反
> 先 `P(mutex)` 再 `P(empty)`，会在缓冲满时死锁：生产者**拿着锁**去等空位，而空位要消费者取走产品才会有，消费者却拿不到锁。两边互相等，谁都动不了。
> 记一条通用规则：**互斥信号量永远放在最内层**，先同步后互斥。所有经典同步问题都适用，不只是生产者—消费者。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：生产者消费者中的三类信号量">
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
<figcaption>图 1：生产者消费者中的三类信号量</figcaption>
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

```text
增加 wmutex 与 readcount 之外的写等待计数：
有写者等待时，新读者阻塞在 readSem 上；
最后一个读者离开时若写者在等，则唤醒一个写者。

权衡：读者并发下降，但写者不会长期饥饿。
```

## 深化：写者优先的代价

- 写优先能减少写者饥饿，但可能降低读者并发度。
- 公平性设计要明确写在题目假设里。
- 读者—写者问题没有唯一正确写法，关键是满足约束。

> [!TIP] 验证很重要
> 用「缓冲满/空」「第一个读者/最后一个读者」等边界场景检查代码。

## 进阶：从 PV 到高级同步

这些经典问题在工程中通常用更高级的机制表达：

- 阻塞队列封装生产者消费者；
- 读写锁实现读者写者；
- 资源有序分配避免哲学家死锁。

考试写 PV 是为了训练「把约束变成同步操作」的能力，工程上应优先用成熟抽象。

## 常见坑

1. 生产者先 P(mutex) 再 P(empty)
2. 读count 不加锁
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
