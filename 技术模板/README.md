# 中文研发技术报告

打开 [main.pdf](main.pdf) 查看直线运动的速度规划算例。题页不印页码，目录用小写罗马数字，正文从第 1 页开始。每章独立成文件，短章可在同一页连续排版。

## 开始写作

1. 在 [metadata.tex](metadata.tex) 填写题名和页眉短标题。封面信息依次为文档编号、文档类型、所属项目、作者、文档版本、文档状态和更新日期。副标题和各信息行留空时自动隐藏。更新日期为固定值，修订文档时手动更新。
2. 打开 [main.tex](main.tex) 调整章节顺序。正文放在 [chapters/](chapters/)，一个文件对应一章。文件名前缀只用于排序，编号由 LaTeX 生成。
3. 在 VS Code 中以项目根目录打开工作区，保存正文后查看预览。按 Ctrl+Alt+B 可手动编译，Ctrl+Alt+V 打开支持跳转的 PDF。

新增章节时可从下面三行开始。将它保存为 `chapters/09-example.tex`，并在主文件的附录部分之前加入 `\input{chapters/09-example}`。

```latex
% !TEX root = ../main.tex
\chapter{新章节标题}\label{chap:example}
\section{本章目标}
```

长章名可写成 `\chapter[简短章名]{完整章名}`，短名用于目录和页眉。引用章节时用 `第~\ref{chap:example}~章`。精简示例时也要清理被删除章节的引用，特别是第 3 章的公式和第 6 章的测试引用。

## 封面填写与换行

封面在 PDF 书签中排在目录之前，不在纸面目录中另列。字段全部留空时，两条横线也会隐藏。页面会根据标题和信息栏的实际高度重新分配留白。

- 在 `\doctitle` 中填写完整题名，在 `\docshorttitle` 中填写页眉短标题。封面按实际宽度依次试排 27.5、25 和 23 bp，仍放不下时自动分行。
- 自动分行按字宽平衡行长，可能拆开中文术语。需要指定断句时，在 `\doccovertitle` 中填入分行后的题名。手动模式使用原始大字号，题名改动时应同步修改或清空此字段。
- 多位作者用顿号分隔。项目名称和作者名单超过内容列宽时自动换行，续行与内容列左对齐。连续且没有断点的长英文标识符建议改用简写。

可在 [metadata.tex](metadata.tex) 中替换对应定义，例如

```latex
\newcommand{\doctitle}{基于多传感器融合的移动机器人自主定位与路径规划}
\newcommand{\doccovertitle}{基于多传感器融合的\\移动机器人自主定位与路径规划}
\newcommand{\docshorttitle}{移动机器人定位与路径规划}
\newcommand{\docauthor}{张三、李四、王小明}
```

## 自动目录

目录标题和章名用华文楷体，节名和小节名用华文仿宋，编号和页码用 Times New Roman。条目与页码都可点击。目录页脚居中显示 10.5 pt 深灰色（`#555555`）小写罗马页码。续页标题用 12.5 pt 华文楷体，沿用主标题的松绿色（`#18734F`）。正文从 1 开始。

目录左右页边距各 35 mm，上下各 25 mm。各级编号栏设置最小宽度，遇到较长编号时自动加宽，换行后与标题文字对齐。可在 [styles/contents.sty](styles/contents.sty) 中调整目录版心、字号和行距。目录结束后自动恢复正文页边距。

在 [metadata.tex](metadata.tex) 末尾的 `\ReportNavigation` 中设置目录和 PDF 导航。层级从 0 开始，依次对应章（3）、节（3.2）、小节（3.2.1）和更细一级的标题（3.2.1.1）。

| 设置 | 默认值 | 用法 |
| --- | --- | --- |
| `toc` | `true` | 设为 `false` 可省略主目录，保留封面和正文书签。正文仍从第 1 页开始 |
| `toc-depth` | `2` | 纸面目录收录到哪一级，可选 0～2 |
| `list-figures` | `false` | 设为 `true` 时自动生成插图目录 |
| `list-tables` | `false` | 设为 `true` 时自动生成表格目录 |
| `list-listings` | `false` | 按代码块的题注生成代码清单目录 |
| `list-symbols` | `false` | 按 [symbols.tex](frontmatter/symbols.tex) 生成数学符号表 |
| `list-acronyms` | `false` | 按 [acronyms.tex](frontmatter/acronyms.tex) 生成缩略语表 |
| `bookmarks-depth` | `3` | PDF 书签收录到哪一级，可选 0～3 |
| `bookmarks-open-level` | `0` | 打开时书签显示到哪一级，可选 0～3。默认只显示顶层，读者可手动展开下级 |
| `header-links` | `true` | 点击正文页眉左侧题名返回目录，点击右侧章名返回该章开头。设为 `false` 可关闭两处跳转 |

例如，长报告只需将 `toc-depth` 改为 `1`，纸面目录就只列章和节，PDF 书签仍保留更细的标题。若希望打开时直接看到各节，再将 `bookmarks-open-level` 改为 `1`。阅读器可能沿用自己的书签显示偏好。

请保留主文件中的 `\input{frontmatter/contents}`。关闭主目录时，页眉左侧自动取消链接，右侧仍可跳转。同页有多章时，右侧返回页眉所示的章。

### PDF 书签自动分组

封面和正文各章保持顶层。主目录与实际生成的辅助目录、符号表、缩略语表合计至少两项时，归入“前置内容”。附录有两章及以上时，归入“附录”。每组独立判断，只有一项时直接显示该项，空组不显示。点击组名可跳到组内第一项。

分组只改变 PDF 书签树，纸面目录、文档编号和页码保持原样。`bookmarks-depth` 仍按章、节等标题层级筛选，分组不占用收录深度。`bookmarks-open-level` 按书签树的实际层级生效，默认值 `0` 折叠分组，改为 `1` 可在打开时显示组内第一层。更改目录开关或增删附录后，用 XeLaTeX 编译两遍，若有重新编译提示则继续编译至稳定。

### 前置页与续页

各页可以分别启用，顺序为主目录、插图目录、表格目录、代码清单目录、数学符号表、缩略语表。每一类另起一页，连续使用小写罗马页码。各自的第二页起，页眉自动显示“目录（续）”“插图目录（续）”等标题。启用的非空列表均有独立的 PDF 书签，主目录开启时也会列出对应入口。

插图和表格的编号、题名与页码由正文的 `\caption` 自动生成。点击题名或页码可跳转到正文题注。长题注可用方括号指定目录短题名，例如在 `figure` 环境里写

```latex
\caption[理论位移曲线]{6 m 算例的理论位移曲线，虚线标出两次切换时刻}
```

代码块使用 `listings` 宏包。设置 `caption` 后，代码按章编号，开启代码清单目录后可从题名或页码跳转。设置 `nolol=true` 可将个别代码块排除在目录外。

```latex
\begin{lstlisting}[language=Python,caption={计算峰值速度},label={lst:peak}]
peak_speed = min(speed_limit, (acceleration * distance) ** 0.5)
\end{lstlisting}
见代码~\ref{lst:peak}。
```

没有对应条目时，编译稳定后自动省略该目录。索引文件 `.lof`、`.lot`、`.lol` 与其他辅助文件一起保存在 `.build/`。修改设置后用 XeLaTeX 编译两遍。首次生成多页目录、增删整类题注或改变目录页数时，如果日志仍提示重新编译，请再编译一次以更新主目录页码和书签。

### 数学符号表与缩略语表

在 [symbols.tex](frontmatter/symbols.tex) 和 [acronyms.tex](frontmatter/acronyms.tex) 中逐行维护定义，按填写顺序排版。符号直接写数学表达式，第四项为代码变量原文，可含下划线，未定义时写 `{}`。缩略语文件中的机器人术语为示例，请按实际报告替换。

```latex
% frontmatter/symbols.tex
\ReportSymbol{v_p}{规划峰值速度}{m/s}{peakSpeed}
\ReportSymbol{a}{加速度幅值}{m/s\(^2\)}{}

% frontmatter/acronyms.tex
\ReportAcronym{MPC}{Model Predictive Control}{模型预测控制}
```

这两张表会在跨页时重复表头，不占用正文的表格编号。清空条目后不生成相应页面。仅使用 XeLaTeX，无需额外运行索引程序。

## 附录

在 [main.tex](main.tex) 末尾取消以下两行的注释，即可启用[采样核对示例](chapters/appendix-sampling.tex)。

```latex
\appendix
\input{chapters/appendix-sampling}
```

整份报告只写一次 `\appendix`。每个附录文件从 `\chapter{标题}\label{app:...}` 开始，在主文件中按顺序追加 `\input`。每份附录另起一页，沿用正文页码。附录按 A、B 排列，节编号为 A.1、A.2，各类图、表、公式和代码分别从 A-1 起编。主目录、PDF 书签和页眉沿用正文的导航设置。引用示例可写 `附录~\ref{app:sampling}`。

## 版式与资源

| 入口 | 负责内容 |
| --- | --- |
| [styles/theme.sty](styles/theme.sty) | 封面和目录共用的字体、标题色、图线颜色、正文行距和表格字号 |
| [styles/contents.sty](styles/contents.sty) | 各类目录、符号表、缩略语表与续页样式 |
| [styles/layout.sty](styles/layout.sty) | 页边距、页眉页脚、标题层级、导航配置解析、编号及题注 |
| [styles/outline.sty](styles/outline.sty) | 按实际生成的前置页和附录章组织 PDF 书签，沿用 XeLaTeX 的 hyperref 书签记录 |
| [styles/cover.sty](styles/cover.sty) | 封面独立页边距、标题自适应、字段换行、横线与留白 |
| [frontmatter/cover.tex](frontmatter/cover.tex) | 居中题页。短文档可在主文件里注释掉这一行输入 |
| [frontmatter/contents.tex](frontmatter/contents.tex) | 自动目录及正文页码切换 |
| [figures/](figures/) | 示例使用 TikZ 绘制两张矢量图，替换正文后可按需移除 |

默认使用 A4 单面、12 pt 基础字号和 2.5 cm 页边距。需要每章另起一页时，在布局文件的章标题设置中将 `break=\reportchapterbreak` 改为 `break=\clearpage`。

封面主标题和字段名使用华文楷体，副标题和字段内容中的中文使用华文仿宋。英文和数字使用 Times New Roman。缺少相应字体时，封面回退到 CTeX 字体集的楷体、仿宋或 LaTeX 默认西文字体。换电脑后需复查断行和分页。

封面主标题与上下横线的颜色分别由 [styles/theme.sty](styles/theme.sty) 中的 `CoverTitleColor`、`CoverTopRule` 和 `CoverBottomRule` 控制。封面四边默认各留 25 mm，封面结束后恢复正文的页面设置。

## 模板版本

报告版本由 `metadata.tex` 中的 `\docversion` 控制。模板本身的版本在 [styles/layout.sty](styles/layout.sty) 中由 `\ReportTemplateVersion` 定义，写入 PDF 属性的“创建程序”（Creator），不占用封面。发布新版模板时同步更新 [变更记录](CHANGELOG.md)。日常编写报告只改报告版本。

## 独立编译

复制整个技术模板目录即可，无需上级目录中的参考资料或另一套模板。使用较新的 MiKTeX 或 TeX Live，编译器选 XeLaTeX。示例使用 CTeX、AMS 数学、TikZ、booktabs、tabularx、longtable、listings、geometry、fancyhdr 和 hyperref 等常用宏包。

在模板目录下运行以下 PowerShell 命令即可复现工作区的输出布局。

```powershell
New-Item -ItemType Directory -Path '.build' -Force | Out-Null
foreach ($pass in 1, 2) {
    xelatex '-output-directory=.build' -synctex=1 -interaction=nonstopmode -file-line-error -halt-on-error main.tex
    if ($LASTEXITCODE -ne 0) { throw '请检查 .build/main.log' }
}
Copy-Item -LiteralPath '.build/main.pdf' -Destination 'main.pdf'
```

增删章节后，按日志提示重新编译，直到目录、页码和引用稳定。
