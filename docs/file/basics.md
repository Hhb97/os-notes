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

```text
打开 /home/user/note.txt
1. 根目录 inode → 找 home 目录项
2. home inode → 找 user 目录项
3. user inode → 找 note.txt 目录项 → 得到 inode 号
4. 读 inode → 数据块地址 → 读文件
```

## 深化：硬链接与软链接

- 硬链接指向同一 inode，删除原文件后仍可访问。
- 软链接保存路径字符串，原文件删除后失效。
- 硬链接不能跨文件系统，软链接可以。

> [!TIP] 删除不等于擦除
> unlink 只是移除目录项并减少链接计数；数据块可能被复用，恢复工具有机会找回。

## 进阶：日志文件系统

直接在磁盘上改元数据，掉电可能导致不一致。日志文件系统先写日志再提交：

- 元数据变更先写入日志区；
- 写完日志再更新实际结构；
- 崩溃后重放或回滚日志。

这用「顺序写」换取一致性，是文件系统可靠性的核心机制。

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
