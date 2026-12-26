# Go 语言圣经

**The Go Programming Language**

中文译注 · Alan A. A. Donovan、Brian W. Kernighan · Addison-Wesley, 2016 · 第 1 版

[书库首页](https://juanniaoxx.github.io/CS-Books-Chinese/) · [开始阅读](https://juanniaoxx-books.github.io/Go-Programming-Language-Chinese/) · [完整目录](https://juanniaoxx-books.github.io/Go-Programming-Language-Chinese/contents/) · [术语表](https://juanniaoxx-books.github.io/Go-Programming-Language-Chinese/glossary/) · [GitHub 源码](https://github.com/juanniaoxx-books/Go-Programming-Language-Chinese)

> 从 hello world 到并发、测试、反射与 unsafe，读懂 Go 的设计，也把 1.5 时代的旧代码迁到 1.27。

## 导读

《The Go Programming Language》用一条从 hello world 通向并发服务器、接口、测试、反射与 unsafe 的路线，把语言规则落到可运行的程序上。它篇幅克制、例子密集，是系统学习 Go 的经典入门书。

本译本将 13 章编为 3 / 4 / 4 / 3 的四卷，逐段对照原书校订，保留代码、输出、图像与全部练习。正文仍以 Go 1.5 为语境，另用随文版本注记和附录 A 补齐 Go 1.6 至 1.27 的变化。

**适合读者**：Go 初学者与有经验的开发者；准备系统学习 Go、重读经典或把旧版代码迁到 Go 1.27 的人。

**阅读建议**

- 第 1–3 章从程序、类型与字符串打底；第 4 章起进入切片、映射、结构体和 JSON。
- 第 5–7 章讨论函数、方法与接口；第 8–11 章进入 goroutine、共享内存、包工具与测试。
- 第 12–13 章深入反射、unsafe 与 cgo；需要把旧代码带到现在时，先查附录 A。

## 内容概览

正文第 1–13 章与新增附录 A；原书前言、书后索引等前后附件未收录。全套 135 道练习保留。

| 卷 | 主题 | 范围 | 篇数 |
| --- | --- | --- | --- |
| 第一卷 | 语言基础 | 第 1–3 章 | 3 |
| 第二卷 | 抽象建模 | 第 4–7 章 | 4 |
| 第三卷 | 并发工程 | 第 8–11 章 | 4 |
| 第四卷 | 进阶演进 | 第 12–13 章与附录 A | 3 |

<details>
<summary>展开完整章目（14 篇）</summary>

**第一卷　语言基础**

- 第 1 章　入门
- 第 2 章　程序结构
- 第 3 章　基本数据类型

**第二卷　抽象建模**

- 第 4 章　复合数据类型
- 第 5 章　函数
- 第 6 章　方法
- 第 7 章　接口

**第三卷　并发工程**

- 第 8 章　Goroutine 与通道
- 第 9 章　共享变量下的并发
- 第 10 章　包与 Go 工具
- 第 11 章　测试

**第四卷　进阶演进**

- 第 12 章　反射
- 第 13 章　底层编程
- 附录 A　从 Go 1.5 到 1.27：版本迁补

</details>

## 译本特色

- 13 章 + 1 个版本迁补附录，四卷篇幅 3 / 4 / 4 / 3，章序与原书一致。
- 34 张随文图像（含动画）、全部代码块、输出与 135 道练习；图号、例号沿用原书。
- Go 1.5→1.27 版本迁补覆盖 22 个版本，38 条随文注记与 6 条主题迁移路线相互索引，不含 1.28 RC。
- 195 条中英术语对照；全文可检索，代码可复制，插图可放大。
- 术语首次出现写作「中文（English）」，书末[术语表](https://juanniaoxx-books.github.io/Go-Programming-Language-Chinese/glossary/)收录 195 条。
- 全文可检索，支持浅色/深色模式、字号调节与阅读进度；插图可点击放大；代码块可一键复制。

## 书库导航

同一书架上的全部书目：

| 分类 | 书目 |
| --- | --- |
| 系统与底层 | [操作系统：三个简单部分](https://juanniaoxx-books.github.io/OSTEP_Chinese/) · [UNIX 环境高级编程](https://juanniaoxx-books.github.io/APUN-Chinese/) · [Linux/UNIX 系统编程接口](https://juanniaoxx-books.github.io/Linux-UNIX-/) · [深入理解计算机系统](https://juanniaoxx-books.github.io/CSAPP-Chinese/) · [计算机程序的构造和解释](https://juanniaoxx-books.github.io/SICP-Chinese/) |
| C++ 语言与工程 | [C++ Primer 第 5 版](https://juanniaoxx-books.github.io/C-Primer_Chinese/) · [Effective C++ 双卷中文译注](https://juanniaoxx-books.github.io/Effective-morden-C-Chinese-Version/) · [C++ 模板：完整指南](https://juanniaoxx-books.github.io/Cpp_Templates-Chinese-Version/) · [C++ 并发编程实战](https://juanniaoxx-books.github.io/C-Concurrency-in-Action-Chinese-Version/) · [STL源码剖析](https://juanniaoxx-books.github.io/STL-/) |
| Go 语言与并发 | [Go 并发编程](https://juanniaoxx-books.github.io/Concurrency-in-Go-Chinese/) · **Go 语言圣经** |
| 数据、网络与算法 | [数据库系统概念](https://juanniaoxx-books.github.io/CMU15445_Book/) · [数据密集型应用系统设计](https://juanniaoxx-books.github.io/DDIA-Chinese/) · [算法导论](https://juanniaoxx-books.github.io/CLRS-Chinese/) · [深入浅出 SQL](https://juanniaoxx-books.github.io/Head-First-SQL-Chinese/) · [计算机网络：自顶向下方法](https://juanniaoxx-books.github.io/ComputerNetwork_Top_to_Down_Chinese/) · [破解编程面试：189 道编程题与解答](https://juanniaoxx-books.github.io/CTCI-Chinese-Version/) |
| 数学基础 | [具体数学](https://juanniaoxx-books.github.io/Concrete-Mathematics-Chinese/) |
| 编译与语言 | [编译器设计](https://juanniaoxx-books.github.io/Engineering-a-Compiler-Chinese/) |

## 版权说明

本书译文仅供学习交流。原书版权归 Alan A. A. Donovan、Brian W. Kernighan 与 Addison-Wesley, 2016 所有，请勿用于商业用途。
