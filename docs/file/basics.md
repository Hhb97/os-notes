---
level: 基础
tags: [文件系统, 文件, 目录, inode, 元数据]
summary: 文件与文件系统的抽象、文件属性与操作、目录结构与 inode 的作用。
---

# 文件系统基础

> [!ABSTRACT] 一句话版本
> - 文件系统把块设备抽象成「文件」与「目录」，屏蔽底层扇区细节。
> - 文件 = 数据 + 元数据；文件名到数据的映射由目录与索引结构完成。
> - inode 保存文件元信息与数据块指针，目录本身也是文件。

## 一、文件概念

文件是逻辑记录集合，常见操作：创建、打开、读、写、关闭、删除、重命名。

属性包括：名称、类型、大小、权限、时间戳、所有者、数据块位置。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：从路径到数据块的映射链路">
<text class="ts" x="380" y="24" text-anchor="middle">文件系统用名字映射代替地址记忆</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">路径名</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">/a/b.txt</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">目录项</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">名字→inode</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">inode</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">元数据+块指针</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">数据块</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">实际内容</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">打开文件表</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">偏移/状态</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">目录项管名字 · inode 管元数据 · 打开表管状态</text>
</svg>
<figcaption>图 1：从路径到数据块的映射链路</figcaption>
</figure>

## 二、目录结构

| 结构 | 特点 |
| --- | --- |
| 单级 | 简单，重名困难 |
| 二级 | 按用户隔离 |
| 树形 | 现代主流，路径清晰 |
| 无环图 | 支持硬链接/共享 |

路径解析：从根目录逐级查目录项，找到目标 inode。

<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：路径解析逐级查目录项得到 inode">
<text class="th" x="380" y="34" text-anchor="middle">路径解析：一级一级查目录项</text>
<text class="tm" x="380" y="64" text-anchor="middle">/home/user/a.txt</text>
<rect class="b1" x="30" y="90" width="160" height="46" rx="9"/>
<text class="tb" x="110" y="106" text-anchor="middle" dominant-baseline="middle">根目录 inode</text>
<text class="ts" x="110" y="126" text-anchor="middle" dominant-baseline="middle">固定已知</text>
<line class="l" x1="190" y1="113" x2="210" y2="113" marker-end="url(#arr)"/>
<rect class="b2" x="210" y="90" width="160" height="46" rx="9"/>
<text class="tb" x="290" y="106" text-anchor="middle" dominant-baseline="middle">查 home</text>
<text class="ts" x="290" y="126" text-anchor="middle" dominant-baseline="middle">得到 inode 号</text>
<line class="l" x1="370" y1="113" x2="390" y2="113" marker-end="url(#arr)"/>
<rect class="b2" x="390" y="90" width="160" height="46" rx="9"/>
<text class="tb" x="470" y="106" text-anchor="middle" dominant-baseline="middle">查 user</text>
<text class="ts" x="470" y="126" text-anchor="middle" dominant-baseline="middle">得到 inode 号</text>
<line class="la" x1="550" y1="113" x2="570" y2="113" marker-end="url(#arr-a)"/>
<rect class="b3" x="570" y="90" width="160" height="46" rx="9"/>
<text class="tb" x="650" y="106" text-anchor="middle" dominant-baseline="middle">查 a.txt</text>
<text class="ts" x="650" y="126" text-anchor="middle" dominant-baseline="middle">得到文件 inode</text>
<text class="ts" x="380" y="166" text-anchor="middle">每一级都要读一次目录文件、再读一次 inode</text>
<rect class="bg" x="40" y="180" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="198" text-anchor="middle" dominant-baseline="middle">所以路径越深，open 的开销越大——这是 dentry 缓存存在的原因</text>
<text class="ts" x="380" y="218" text-anchor="middle" dominant-baseline="middle">inode 里没有文件名：名字在目录项里，这是硬链接能成立的前提</text>
</svg>
<figcaption>图 2：文件名属于目录项，不属于 inode——想通这点，硬链接就不难理解</figcaption>
</figure>

这个过程有两个值得记住的推论：

- **路径越深，`open` 的开销越大**，因为每一级都要读目录文件再读 inode。这正是内核维护 dentry（目录项）缓存的原因；
- **inode 里并不存文件名**——名字存在目录项里，inode 只存属性和数据块位置。想通这一点，硬链接就不难理解了：两个目录项指向同一个 inode，所以它们是完全平等的，删掉任意一个另一个照样能用。

## 三、inode

inode 存：文件类型、权限、大小、时间戳、链接计数、数据块地址。

目录项把「文件名 → inode 号」关联起来；删除文件通常只是减少链接计数。

> [!NOTE] 文件名不在 inode 中
> 同一个 inode 可以有多个名字（硬链接）。

## 四、打开文件

系统维护打开文件表：进程级表项指向系统级表项，后者包含文件偏移与 inode 指针。

多次 open 同一文件可有独立偏移，dup 共享偏移。

## 例子：路径解析

打开 `/home/user/docs/a.txt`，内核要做多少次磁盘访问？

**缓存全不命中的最坏情况：**

```text
1.  读根目录 / 的 inode              1 次
2.  读 / 的数据块，找到 home 的 inode 号   1 次
3.  读 home 的 inode                 1 次
4.  读 home 的数据块，找 user         1 次
5.  读 user 的 inode                 1 次
6.  读 user 的数据块，找 docs         1 次
7.  读 docs 的 inode                 1 次
8.  读 docs 的数据块，找 a.txt        1 次
9.  读 a.txt 的 inode                1 次
10. 读 a.txt 的数据块                1 次
                                   ────
                                   10 次
```

**每多一层目录，多两次磁盘访问。** 按 SSD 每次 100 μs 算，这一次 `open` 就是 1 ms——而文件内容只有最后一次。

**有了 dentry 缓存之后：**

```text
前八步全部命中内存中的目录项缓存     约 1 μs
只剩第 9、10 步真正读盘             约 200 μs
```

快了五倍，而且目录层级再深也不怎么增加成本。

这解释了两件事：

**一、为什么 dentry 缓存对文件系统性能影响这么大。** 它省掉的不是一次磁盘访问，是「每层目录两次」这个乘数。

**二、为什么深目录树在冷缓存下特别慢。** 一个 `node_modules` 里几十万个文件、十几层目录的项目，第一次遍历要付的代价是 `文件数 × 层数 × 2` 次访问——这就是为什么首次构建那么慢，而第二次快得多。

## 深化：硬链接与软链接

- 硬链接指向同一 inode，删除原文件后仍可访问。
- 软链接保存路径字符串，原文件删除后失效。
- 硬链接不能跨文件系统，软链接可以。

> [!TIP] 删除不等于擦除
> unlink 只是移除目录项并减少链接计数；数据块可能被复用，恢复工具有机会找回。

## 进阶：日志文件系统

文件系统最怕的不是慢，是崩在半路：

<figure class="fig">
<svg viewBox="0 0 760 282" class="dg" role="img" aria-label="图 3：一次文件追加写涉及三处更新，崩在中间会导致不一致">
<text class="th" x="380" y="28" text-anchor="middle">一次追加写，要改三个地方</text>
<rect class="b1" x="40" y="62" width="200" height="40" rx="8"/>
<text class="ts" x="140" y="82" text-anchor="middle" dominant-baseline="middle">① 分配一个数据块</text>
<line class="l" x1="240" y1="82" x2="258" y2="82" marker-end="url(#arr)"/>
<rect class="b1" x="260" y="62" width="200" height="40" rx="8"/>
<text class="ts" x="360" y="82" text-anchor="middle" dominant-baseline="middle">② 写数据进去</text>
<line class="l" x1="460" y1="82" x2="478" y2="82" marker-end="url(#arr)"/>
<rect class="b1" x="480" y="62" width="240" height="40" rx="8"/>
<text class="ts" x="600" y="82" text-anchor="middle" dominant-baseline="middle">③ 更新 inode 的大小与指针</text>
<line class="la" x1="360" y1="102" x2="360" y2="128" marker-end="url(#arr-a)"/>
<rect class="b4" x="230" y="132" width="300" height="40" rx="8"/>
<text class="ts" x="380" y="152" text-anchor="middle" dominant-baseline="middle">在这里崩溃：块被占了，但没人指向它</text>
<text class="ta" x="380" y="196" text-anchor="middle">结果是空间泄漏，fsck 要全盘扫描才能发现</text>
<rect class="bg" x="40" y="210" width="680" height="62" rx="9"/>
<text class="th" x="380" y="230" text-anchor="middle">日志的做法：先把「打算做什么」写下来</text>
<text class="ts" x="380" y="252" text-anchor="middle">崩溃后重放日志即可，不用全盘扫描</text>
<text class="ts" x="380" y="268" text-anchor="middle">代价是同一份元数据要写两次</text>
</svg>
<figcaption>图 3：三步之间的任意一个断点，都对应一种不一致状态</figcaption>
</figure>

**没有日志时，崩溃后要靠 fsck 全盘扫描**——检查每个块是否被引用、每个 inode 的链接数对不对。一块 10 TB 的盘扫一次可能要几小时，而这几小时里服务是不可用的。

日志把恢复时间从「和磁盘容量成正比」变成「和日志长度成正比」，通常几秒钟。代价是写放大：

| 日志模式 | 写什么进日志 | 安全性 | 写放大 |
| --- | --- | --- | --- |
| `journal` | 元数据 + 数据 | 最高 | 2 倍 |
| `ordered`（默认） | 只记元数据，但保证数据先落盘 | 高 | 约 1.1 倍 |
| `writeback` | 只记元数据，不保证顺序 | 低 | 最小 |

**`ordered` 是默认值，而它的巧妙之处在那个「保证数据先落盘」**：元数据日志提交之前，对应的数据块必须已经写下去了。这样即使崩在中间，也不会出现「inode 指向一个还没写数据的块」——那种情况会让用户读到别人的旧数据，是比空间泄漏严重得多的问题。

**日志结构文件系统（LFS）走的是另一条路**：干脆把整个文件系统当成一个只追加的日志，所有写都变成顺序写。这在机械盘时代很有吸引力（顺序写比随机写快几十倍），代价是要不停做垃圾回收——**而这套思路后来在固态盘的 FTL 和 LSM-Tree 存储引擎里被完整继承了下来**。

## 常见坑

1. 认为文件名存在 inode 里
2. 硬链接跨文件系统
3. 多个 open 共享偏移却未意识到
4. 把目录当普通数据文件却忽略特殊权限
5. 删除文件就认为数据立即清零

## 自测题

> [!QUESTION] 文件由哪两部分组成？
> 数据与元数据；元数据包括权限、大小、时间戳与数据块位置等。

> [!QUESTION] inode 的作用是什么？
> 保存文件元信息与数据块指针；目录项负责把文件名映射到 inode。

> [!QUESTION] 硬链接与软链接的区别是什么？
> 硬链接指向同一 inode；软链接保存目标路径，目标删除后失效。

> [!QUESTION] 为什么多次 open 同一文件可以有独立偏移？
> 每次 open 创建独立的打开文件表项，指向系统打开文件表与 inode。
