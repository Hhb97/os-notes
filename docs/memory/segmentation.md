---
level: 基础
tags: [分段, 段页式, 共享, 保护]
summary: 分段管理的基本思想、段表与地址转换，以及段页式结合两者的优势。
---

# 分段与段页式

> [!ABSTRACT] 一句话版本
> - 分段按程序的逻辑单位（代码段、数据段、栈段）划分，便于共享与保护。
> - 分段是二维地址空间：段号 + 段内偏移；段长不固定。
> - 段页式先分段再分页，兼有分段的可共享性与分页的离散分配。

## 一、分段地址转换

```text
逻辑地址 = 段号 s + 段内偏移 d
物理地址 = 段基址 + d   （需检查 d < 段长）
```

段表项含段基址与段长度，越界检查天然支持保护。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：段页式的地址转换链路">
<text class="ts" x="380" y="24" text-anchor="middle">分段管语义，分页管物理分配</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">段号</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">逻辑模块</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">段表</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">基址+长度</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">页表</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">段内分页</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">物理地址</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">页框+偏移</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">检查</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">越界/权限</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">段页式访问慢，通常靠快表缓存</text>
</svg>
<figcaption>图 1：段页式的地址转换链路</figcaption>
</figure>

## 二、分页 vs 分段

| 维度 | 分页 | 分段 |
| --- | --- | --- |
| 划分单位 | 固定大小物理块 | 逻辑模块，长度可变 |
| 地址空间 | 一维 | 二维 |
| 碎片 | 页内碎片 | 外部碎片 |
| 共享保护 | 按页，较粗 | 按段，自然 |

<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：分页是一维线性地址，分段是二维的段号加偏移">
<text class="th" x="380" y="34" text-anchor="middle">一维 vs 二维：地址空间形态不同</text>
<text class="ts" x="40" y="76" dominant-baseline="middle">分页</text>
<rect class="b2" x="140" y="58" width="560" height="36" rx="7"/>
<text class="ts" x="420" y="76" text-anchor="middle" dominant-baseline="middle">一条连续的线性地址，页的划分对程序员不可见</text>
<text class="ts" x="40" y="140" dominant-baseline="middle">分段</text>
<rect class="b3" x="140" y="122" width="160" height="36" rx="7"/>
<text class="ts" x="220" y="140" text-anchor="middle" dominant-baseline="middle">代码段</text>
<rect class="b3" x="320" y="122" width="160" height="36" rx="7"/>
<text class="ts" x="400" y="140" text-anchor="middle" dominant-baseline="middle">数据段</text>
<rect class="b3" x="500" y="122" width="160" height="36" rx="7"/>
<text class="ts" x="580" y="140" text-anchor="middle" dominant-baseline="middle">栈段</text>
<text class="ts" x="380" y="180" text-anchor="middle">每段独立编号、独立长度，地址是（段号, 段内偏移）</text>
<rect class="bg" x="40" y="194" width="680" height="32" rx="9"/>
<text class="ts" x="380" y="210" text-anchor="middle" dominant-baseline="middle">分段是程序员可见的逻辑划分，所以共享和保护能按模块做</text>
</svg>
<figcaption>图 2：分页为了管内存，分段为了贴合程序结构</figcaption>
</figure>

表里「一维 vs 二维」这一行最容易背下来却说不清。**分页下地址就是一条连续的数**，页的边界在哪对程序员完全不可见；**分段下地址是（段号, 段内偏移）两个量**，段的划分正是程序本身的逻辑结构。

这决定了保护和共享的粒度：分页只能按固定大小的页来设权限，而分段天然可以"整个代码段只读、整个数据段可写"，因为段本身就是有意义的单位。

## 三、段页式

先把用户程序分段，再把每段分页。逻辑地址 = 段号 + 段内页号 + 页内偏移。

地址转换：段表 → 该段的页表 → 页框号 → 物理地址。

> [!TIP] 访问次数
> 段页式若无快表，一次访存要查段表、页表再访存，共三次内存访问。

## 四、应用场景

共享库常以段为单位共享；代码段可读不可写、数据段可写不可执行，都是分段思想的体现。

## 例子：段页式地址划分

32 位地址，段号 8 位、页号 12 位、页内偏移 12 位：

```text
31      24 23        12 11         0
┌─────────┬────────────┬────────────┐
│  段号 8 │   页号 12  │  偏移 12   │
└─────────┴────────────┴────────────┘

段表项数   = 2^8  = 256 个段
每段页数   = 2^12 = 4096 页
页大小     = 2^12 = 4 KB
每段最大   = 4096 × 4 KB = 16 MB
总空间     = 256 × 16 MB = 4 GB  ✓ 正好是 32 位
```

一次地址转换要查两张表：

```text
1. 用段号查段表 → 得到该段页表的基址    一次访存
2. 用页号查页表 → 得到物理页框号        一次访存
3. 拼上偏移     → 访问真正的数据        一次访存
共三次访存，TLB 命中时只要一次
```

**三次访存是段页式的固有代价**，比纯分页的两次还多一次。这就是为什么它没有成为主流。

段页式想同时拿到两样东西：

- **段的好处**：按逻辑单位划分（代码段、数据段、栈段），每段可以有独立的保护属性和长度，便于共享。
- **页的好处**：固定大小，没有外碎片。

**但它也继承了两边的复杂度**：既要管段表又要管页表，地址转换多一级，TLB 未命中时的惩罚更大。所以现代系统的选择是——**保留分页，把段的「逻辑划分」功能交给别的机制实现**（比如内存区域描述符、不同的页表项权限位）。

## 深化：二维地址空间

- 分页对用户是一维线性地址；分段需要给出段名与段内偏移。
- C 语言的段式内存布局（text/data/stack）是分段思想残留。

> [!TIP] 共享库为何适合分段
> 一段代码可被多个进程映射，权限统一，避免按页拆分的复杂性。

## 进阶：现代系统的段式残留

x86-64 上段机制并没有被删掉，但剩下的用途很有限：

<figure class="fig">
<svg viewBox="0 0 760 272" class="dg" role="img" aria-label="图 3：x86-64 上段机制保留下来的功能与被废弃的功能">
<text class="th" x="380" y="28" text-anchor="middle">段机制还在，但只剩两个用途</text>
<rect class="bg" x="30" y="52" width="330" height="140" rx="10"/>
<text class="th" x="195" y="74" text-anchor="middle">已经不用的</text>
<text class="ts" x="195" y="104" text-anchor="middle">用段做地址空间划分</text>
<text class="ts" x="195" y="128" text-anchor="middle">段基址与段长度检查</text>
<text class="ts" x="195" y="152" text-anchor="middle">段式的保护属性</text>
<text class="ta" x="195" y="178" text-anchor="middle">全部交给分页做了</text>
<rect class="bg" x="400" y="52" width="330" height="140" rx="10"/>
<text class="th" x="565" y="74" text-anchor="middle">还在用的</text>
<text class="ts" x="565" y="104" text-anchor="middle">FS 与 GS 做线程局部存储</text>
<text class="ts" x="565" y="128" text-anchor="middle">内核用 GS 定位每核数据</text>
<text class="ts" x="565" y="152" text-anchor="middle">特权级仍在段选择子里</text>
<text class="ta" x="565" y="178" text-anchor="middle">当成「额外的基址寄存器」用</text>
<text class="ta" x="380" y="216" text-anchor="middle">64 位模式下段基址被强制为 0，只有 FS 和 GS 例外</text>
<rect class="bg" x="40" y="230" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="247" text-anchor="middle" dominant-baseline="middle">所以它活下来不是因为段式思想，是因为那两个寄存器好用</text>
</svg>
<figcaption>图 3：一个机制可以在名字还在的情况下，功能已经被完全替换</figcaption>
</figure>

**线程局部存储是段机制在今天最主要的用武之地。** 每个线程的 FS 基址指向自己的 TLS 区域，访问 `__thread` 变量时编译器生成 `mov rax, fs:[offset]`——**一条指令就拿到了「当前线程的某个变量」**，不需要先查线程 ID 再算地址。

内核用 GS 做同样的事：指向「当前 CPU 核的私有数据区」，所以读 per-CPU 变量也是一条指令。

这给出一个很有价值的观察：**「段」这个概念作为地址划分手段被淘汰了，但作为「一个隐式的基址寄存器」被留了下来**。保留它的理由和它当初被设计出来的理由完全没关系。

类似的例子在系统里还有不少——**一个机制的实际用途，可能和它名字暗示的东西早就不是一回事了**。所以读源码时遇到「段」「描述符表」这类字眼，先看它在这个上下文里实际做什么，别按教科书的定义去理解。

## 常见坑

1. 把分段当分页计算页框号
2. 段页式不计段表访问
3. 段内偏移不检查越界
4. 认为分段没有碎片
5. 混淆段长与页大小

## 自测题

> [!QUESTION] 分段地址如何转换？
> 用段号查段表得基址与长度，检查偏移小于段长后相加得到物理地址。

> [!QUESTION] 分页与分段的主要区别是什么？
> 分页是固定大小的物理划分，一维地址；分段是逻辑划分，长度可变，二维地址。

> [!QUESTION] 段页式为什么访问内存次数多？
> 需要依次查段表、页表，最后访问目标数据；可用快表缓存缓解。

> [!QUESTION] 分段为什么便于共享与保护？
> 段对应完整逻辑模块，可整体设置权限并映射给多个进程。
