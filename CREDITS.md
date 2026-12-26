# 来源、底稿与编辑记录

## 原书

- 书名：*The Go Programming Language*
- 作者：Alan A. A. Donovan、Brian W. Kernighan
- 出版：Addison-Wesley, 2016，第 1 版
- 站点所用底本：工作区内的 *The Go Programming Language.pdf*（请以实际拥有的原书为准）。

原书文字、插图与商标的权利归原作者及出版方所有。本仓库不主张对原书内容拥有权利，译文仅供非商业的学习与交流。

## 中文译文底稿

正文以社区开源中文译本 **gopl-zh/gopl-zh.github.com** 为底稿，底稿提交为
`376c9817c774ff57dea0ff09b0c23dfd2e418e5a`（2026-07-04）：

- 上游仓库：<https://github.com/gopl-zh/gopl-zh.github.com>
- 上游 README 声明译文采用 CC BY-NC-SA 4.0 许可。
- 上游根目录另附 BSD-3-Clause 许可文本，已原样保存在 `LICENSE.gopl-zh`。

底稿整理者包括柴树杉、Xargin、CrazySssst、foreversmart 以及 gopl-zh 社区贡献者；更完整的名单见上游仓库。

## 本次编辑

- 逐节对照原书重排为 13 章，统一标题、节号、代码围栏、交叉引用、图题和练习格式。
- 将 34 张随文图像移到 `images/chNN/`，为 32 幅编号图补写中文题注，并保留动画演示与补充统计图。
- 对中文行文作技术编辑：保留原意与例证，调整生硬语序、错位标点和误译；代码、公式、图与练习不删改。
- 设计四卷结构（3 / 4 / 4 / 3 章）和双列卷首目录。
- 新增 `data/glossary.tsv` 术语表、Go 1.6–1.27 版本迁补附录和随文版本注记。
- 生成书库 App 的 `cover_gopl.png` 与 `banner_gopl.png` 像素画，并登记到书库的元数据中。

## 版本资料

版本迁补以 Go 官方发布说明为准，逐版查阅 <https://go.dev/doc/go1.6> 至 <https://go.dev/doc/go1.27>，发布日期取自 <https://go.dev/doc/devel/release>。范围止于 Go 1.27 系列（核对至 1.27.5），不包含 Go 1.28 RC。每版的具体来源链接附在附录 A 对应小节。
