# 中文研发技术报告

[使用手册（PDF）](使用手册/main.pdf) · [手册源码](使用手册/main.tex) · [独立源码包](技术模板使用手册-源码.zip)

根目录 [main.tex](main.tex) 是三章写作骨架。先在 [metadata.tex](metadata.tex) 改题名和日期，再写 [概述](chapters/01-overview.tex)、[技术方案](chapters/02-design.tex) 和 [总结](chapters/03-summary.tex)。

[完整技术报告](examples/完整技术报告/main.pdf) · [八章源码](examples/完整技术报告/main.tex) · [示例索引](examples/README.md)

进入每个示例自己的目录编译 `main.tex`。示例引用同一模板的样式，示例数据与写作目录分开。

## PDF 交互与打印

[多图切换、曲线与分层图](examples/交互式文档/main.pdf) · [打印效果](examples/交互式文档/打印版.pdf) · [示例源码](examples/交互式文档/main.tex) · [调用方式](速查手册.md#pdf-图层与打印)

在 metadata.tex 修改 `\ReportInteraction`。默认 standard，交互稿用 interactive，送印前用 print 重新编译。与文档模式独立。

## 机器人与嵌入式绘图

[五页样稿](examples/机器人与嵌入式绘图/main.pdf) · [示例源码](examples/机器人与嵌入式绘图/main.tex) · [参数速查](速查手册.md#机器人与嵌入式绘图)

在 `metadata.tex` 中设 `robotics = true`，可画车体与扫掠轨迹、平面机械臂、雷达与相机范围、路径和代价地图、势场方向、数字波形与 UART、SPI、CAN 时序。单独编译 `examples/机器人与嵌入式绘图/main.tex` 已自动开启该选项。

## 高级科研与算法排版

[六页样稿](examples/高级科研绘图/main.pdf) · [示例源码](examples/高级科研绘图/main.tex) · [参数速查](速查手册.md#高级科研与算法排版)

在 `metadata.tex` 中设 `science = true`，即可画控制框图、Bode 与 Nyquist 频响、三维坐标与轨迹、极坐标、统计分布、矢量场及误差棒，也可标记矩阵和分组表头。单独编译 `examples/高级科研绘图/main.tex` 已自动开启该选项。示例采用模拟数据。

## 研发对比与实验统计

[七页示例](examples/研发实验/main.pdf) · [独立入口](examples/研发实验/main.tex) · [示例章节](examples/研发实验/chapters/11-research.tex) · [命令与统计口径](速查手册.md#研发对比与实验统计)

三种文档模式共用 `styles/research.sty`。时序、对比、参数、验收表和统计可直接使用。曲线与参数网格在 `metadata.tex` 的 `\ReportFeatures` 设置 `plots=true`。进入 `examples/研发实验/`，用 XeLaTeX 编译 `main.tex` 两遍。所有实验值均为模拟数据。

## 从空白文档开始

用 VS Code 打开 `mylatex` 根目录，按 `Ctrl+Shift+P`，执行“任务: 运行任务”，选择 **LaTeX 新建文档**，选择模式并输入名称。打开生成的 `文档/<名称>/` 即可独立写作。当前示例目录不会被改动。

也可以在 **项目根目录** 运行以下任意一条命令。需要 Python 3.9 或更高版本。

```powershell
python tools/new_document.py "路径规划算法" --mode technical
python tools/new_document.py "联调周报" --mode report
python tools/new_document.py "采样笔记" --mode note
```

若当前环境允许 PowerShell 脚本，也可用 `.\tools\new-document.ps1 -Name "路径规划算法" -Mode technical`。两种入口调用同一生成器。同名目录不会被覆盖。

| 选项 | 说明 |
| --- | --- |
| `--title` | 文档题名，默认与目录名相同。含路径分隔符的题名用这个选项单独传入 |
| `--author`、`--project`、`--number` | 默认作者为 Syagao，项目和编号留空。参数写普通文本，生成器负责转义 LaTeX 特殊字符 |
| `--output` | 目标父目录，默认是仓库下的 `文档/`。相对路径从执行命令的位置计算 |

新文档使用创建当天的固定日期，初始版本为 V0.1，状态为草稿。正式稿从 `chapters/01-overview.tex` 起写，汇报和笔记从 `chapters/01-main.tex` 起写。随文档复制独立样式、前置页、检查和导出工具、VS Code 配置及[速查手册](速查手册.md)。图表资源、代码、参考文献与修订记录从空白开始。

需要免安装生成器的起点时，可解压[空白技术文档](examples/起始包/空白技术文档.zip)、[最小日常汇报](examples/起始包/日常汇报.zip)或[最小技术笔记](examples/起始包/技术笔记.zip)。解压后请修改 `metadata.tex` 中的题名、作者和日期。压缩包是固定版本的源文件快照，日常新建建议优先使用生成器。

### 写作辅助

- [57 个 VS Code 片段](.vscode/mylatex.code-snippets)仅对 LaTeX 文件生效。输入 `ml` 后按 `Ctrl+Space`，选择片段并按 `Tab` 跳转到下一字段。
- 用 VS Code 打开 `技术模板/`，在该目录的 Codex 会话里调用 [`$write-mylatex-report`](.agents/skills/write-mylatex-report/SKILL.md)。例如“用 `$write-mylatex-report` 把本次联调记录写成日常汇报，按实测和待验证分别整理，输出 PDF”。从模板目录使用时，新稿默认放在本目录的 `文档/<名称>/`，保留原有示例。
- 若从仓库根目录工作，可直接指定 `技术模板/.agents/skills/write-mylatex-report/SKILL.md`。只复制模板到其他电脑时，请一并保留 `.agents/` 和 `examples/`，没有上级生成器时可用随附的起始包新建文档。

### 检查和交付

下面的命令都从 **新文档自己的目录** 运行。

```powershell
python tools/check_release.py --draft --pdf
python tools/check_release.py
python tools/export_document.py --output "研发文档.zip"
python tools/export_document.py --release --output "研发文档-正式稿.zip"
```

1. 草稿检查允许草稿状态，对示例残留给出文件名和行号提示。检查通过且使用 `--pdf` 才更新 `main.pdf`。普通编译仍由 LaTeX Workshop 负责。
2. 正式检查增加[发布条件](#正式发布检查)。检查器结合 XeLaTeX 最终日志和实际读取的 TeX 文件检查缺图、缺失输入、未解析引用、排版越界、缺字、空起始章、示例题名及编号、TODO 等。示例匹配是启发式检查，代码片段中的同名文本也可能命中。PDF 的图表遮挡、错误的业务含义仍需人工核对。
3. 导出器在独立临时目录用打包的源码重新编译，生成包含新 PDF 的 ZIP。默认按草稿检查，`--release` 需要通过正式检查。目标文件已存在时停止，避免覆盖旧交付。
4. 导出包含主文件、元数据、文献库、速查手册、工具、代码片段和六个资源目录中符合[文件类型清单](tools/export_document.py)的文件。包括未引用的章节、图片、代码和数据。发送前请检查内容。默认排除 `examples/` 和 `starters/`、Git 记录、工作区设置和编译缓存，仅按需带上 SVG 的转换副本。收件人可用 XeLaTeX 或随包的 Python 脚本编译。

## 切换文档模式

在 [metadata.tex](metadata.tex) 开头找到 `\ReportMode`，修改已有定义的最后一个参数。比如，日常汇报使用下面这一行。

```text
\newcommand{\ReportMode}{report}
```

| 模式 | 样稿 | 首页与主目录 | 章标题与正文页眉 |
| --- | --- | --- | --- |
| `technical`（默认） | [正式技术文档](main.pdf) | 独立封面，自动生成主目录 | 第 1 章，页眉显示短题名和章名 |
| `report` | [日常汇报](examples/版式预览/日常汇报示例.pdf) | 居中题名、副标题、作者和日期，下接正文，默认无目录 | 数字章号，从正文第 2 页起显示短题名 |
| `note` | [轻量技术笔记](examples/版式预览/轻量笔记示例.pdf) | 左对齐题名，保留作者和日期，下接正文，默认无目录 | 数字章号，无正文页眉 |

可选信息留空时自动隐藏。正文从第 1 页开始，多页文档页码居中，整份 PDF 只有一页时默认隐藏页码。默认 `chapter-mode = continuous` 允许短章接排，改成 `newpage` 可让第二章及以后的各章另起一页。首章可与题名、摘要和结论接排，附录始终另起一页。

`toc = auto` 让主目录跟随模式。可用 `true` 或 `false` 单独指定。手动开启的主目录、图表目录及符号表等排在正文之前，使用小写罗马数字页码。切换后用 XeLaTeX 编译两遍，更新页码、书签和交叉引用。

### 首页摘要和主要结论

在 [metadata.tex](metadata.tex) 中填写已有的两个字段。两项均可单独使用，留空或只填空格时不显示标签，也不预留高度。使用独立封面时，导读在目录之后的正文首页。使用简洁题名时，导读紧跟题名区。参考[单页汇报示例](examples/版式预览/单页汇报示例.pdf)。

```text
\newcommand{\docabstract}{比较 2 m 和 6 m 两段直线行程的速度曲线，确定机器人何时开始制动。}
\newcommand{\docconclusion}{本例达到限速至少需要 4 m 的行程。行程更短时，应在中点开始制动。}
```

### 只调整一种模式或当前文档

在 `\ReportModeOptions` 内只改目标模式的一行。例如，把汇报模式改成 21 bp 题名、22 mm 正文页边距，并保留主目录。

```text
report = {title-size=21bp, margin=22mm, toc=true},
```

只想在这一份文档临时关闭目录和摘要时，修改已有的 `\ReportOverrides`。恢复为 `{}` 即可撤销临时设置。这里的值在切换模式后仍生效。

```text
\newcommand{\ReportOverrides}{toc=false, abstract=false}
```

同名选项优先使用 `\ReportOverrides`，其次使用 `\ReportModeOptions` 当前模式的设置，其余沿用模板预设和原有的 `\ReportNavigation`、`\ReportBody`。两处都支持下表中的选项。

| 选项 | 取值与作用 |
| --- | --- |
| `cover` | `true` 使用独立封面，`false` 将题名放在正文首页 |
| `toc` | `auto` 跟随模式，`true` 或 `false` 单独开关主目录 |
| `chapter-mode` | `continuous` 连续排版，`newpage` 从第二章起分页 |
| `header` | `full` 显示短题名和章名，`short` 从正文第 2 页起显示短题名，`none` 隐藏页眉与横线 |
| `abstract`、`conclusion` | 默认 `true`，设为 `false` 可保留原文并暂停显示 |
| `title-size` | 文档主标题起始字号，默认依次为 27.5、22、18 bp。简洁题名超过行宽时缩至 90%，仍超宽则自动换行。标题区高度随行数和可选字段调整 |
| `margin` | 正文四边页边距，默认均为 25 mm。独立封面和目录保留各自的版心 |
| `page-number` | `auto` 根据上一遍编译的整份 PDF 页数决定是否显示正文页码，`show` 强制显示，`hide` 隐藏。目录仍用罗马数字页码 |

页数变化后请编译两遍。自动隐藏只改变页脚显示，不影响页码计数、书签或交叉引用。示例中的单页汇报只选用了两章，模板不会为了压到一页而删减正文。

## 开始写作

1. 在 [metadata.tex](metadata.tex) 填写题名和页眉短标题。封面预填文档类型、作者、版本与草稿状态。编号、所属项目与日期先留空。副标题和各信息行留空时自动隐藏。版本与日期可手填或从[修订记录](#修订记录与发布管理)同步。
2. 打开 [main.tex](main.tex) 调整章节顺序。正文放在 [chapters/](chapters/)，一个文件对应一章。文件名前缀只用于排序，编号由 LaTeX 生成。
3. 在 VS Code 中以项目根目录打开工作区，保存正文后查看预览。按 Ctrl+Alt+B 可手动编译，Ctrl+Alt+V 打开支持跳转的 PDF。

新增章节时可从下面三行开始。将它保存为 `chapters/04-example.tex`，并在主文件的 `\ReportPrintReferences` 之前加入 `\input{chapters/04-example}`。

```text
% !TEX root = ../main.tex
\chapter{新章节标题}\label{chap:example}
\section{本章目标}
```

长章名可写成 `\chapter[简短章名]{完整章名}`，短名用于目录和页眉。引用章节时用 `第~\ref{chap:example}~章`。精简完整技术报告示例时也要清理被删除章节的引用，特别是第 3 章的公式和第 6 章的测试引用。

## 修订记录与发布管理

默认沿用手填版本和日期。修订页、版本同步、密级、水印、适用软件和 Git 提交号均可独立选择。先看[文档管理样稿](examples/版式预览/文档管理示例.pdf)的前三页。样稿中的修订说明、软件版本及提交号仅演示排版。

### 启用修订记录

在 [frontmatter/revisions.tex](frontmatter/revisions.tex) 从旧到新追加真实记录。每条依次写版本、日期、修订人和修订内容。日期格式建议与 `\docdate` 统一。

```text
\ReportRevision{V0.1}{2026 年 12 月 20 日}{Syagao}{给出两种速度曲线的计算方法。}
\ReportRevision{V0.2}{2026 年 12 月 28 日}{Syagao}{补充临界行程的边界用例。}
```

在 [metadata.tex](metadata.tex) 中修改已有的 `\ReportManagement`，无需修改主文件。

```text
\newcommand{\ReportManagement}{
  revisions = true,
  sync-revision = true,
  watermark = auto
}
```

| 选项 | 生效规则 |
| --- | --- |
| `revisions` | `true` 且存在记录时，修订页排在独立封面之后、主目录之前。采用罗马页码，跨页重复表头，自动加入前置内容书签，不增加纸面目录条目。没有封面时从修订页开始 |
| `sync-revision` | `true` 时以**最后一条**的版本和日期为准，不比较版本号大小，也不替换文档作者。可只同步而隐藏修订页。空记录时普通编译警告并回退到手填值，正式检查会报错。改回 `false` 即恢复 `\docversion` 和 `\docdate` |
| `watermark` | `off` 关闭。`draft`、`internal` 分别强制显示“草稿”“内部资料”。`auto` 只匹配状态“草稿”和密级“内部资料”，两者同时满足时叠成一行。水印覆盖所有页面，与插图的 `draft` 开关独立 |

### 状态、密级与软件版本

| 字段 | 用法 |
| --- | --- |
| `\docstatus` | 单一状态入口，可填“示例稿”“草稿”“评审稿”“正式发布”“已废弃”，留空隐藏。示例稿保持原有简洁首页，其他非空状态在简洁首页显示版本与状态 |
| `\docclassification` | 按团队约定填写文档密级，例如“内部资料”。可与“正式发布”同时使用。密级和水印是可见标记，PDF 访问权限需另行管理 |
| `\docsoftware` | 记录文档适用的软件及版本，例如 `MotionControl 2.4`。与报告本身的版本分别维护 |
| `\doccommit` | 在所述软件仓库执行 `git rev-parse --short=12 HEAD`，把实际提交号填入字段。支持手填完整提交号。编译时不调用 Git，复制模板或切换分支不会悄悄改变报告依据 |

可选字段留空时不占用信息行。独立封面和简洁首页共用字段。PDF 标题、作者、主题取题名、作者和副标题，关键词保存非空的编号、类型、项目、版本、状态、更新日期、密级、软件版本及提交号。PDF 创建时间仍由编译器写入。对外发送前请检查 PDF 属性中的内部信息。

### 正式发布检查

从技术模板目录执行下列命令。需要 Python 3、XeLaTeX，启用文献时还需要 Biber。

```powershell
python tools/check_release.py
```

检查在 `.build/` 下独立临时目录编译，按需调用 Biber，最多运行四遍 XeLaTeX。不会覆盖预览和交付 PDF，也不会替你修改状态。日常保存仍使用原编译流程。

- 发布检查要求状态为“正式发布”，题名、作者、版本和日期非空。启用修订记录时核对末条版本与日期，检查修订人和修订说明。未更换示例编号或保留可识别的示例内容时，正式检查不通过。
- 检查草稿水印、内部资料水印与密级冲突、图片草稿、缺图、缺字、排版越界、未解析引用及未稳定的目录。填写 Git 提交号时只检查格式，不核验仓库内容。
- 退出码 `0` 表示通过，`1` 表示存在待处理项，`2` 表示工具或编译失败。默认示例稿会因状态而未通过。通过后仍须正常生成交付 PDF，人工核对修订事实、图表、分页和分发范围。

## 正式技术文档的封面填写与换行

封面在 PDF 书签中排在目录之前，不在纸面目录中另列。字段全部留空时，两条横线也会隐藏。页面会根据标题和信息栏的实际高度重新分配留白。

- 在 `\doctitle` 中填写完整题名，在 `\docshorttitle` 中填写页眉短标题。正式模式的封面默认依次试排 27.5、25 和 23 bp，仍放不下时自动分行。调整 `title-size` 后三档字号等比例变化。
- 自动分行按字宽平衡行长，可能拆开中文术语。需要指定断句时，在 `\doccovertitle` 中填入分行后的题名。手动模式使用原始大字号，题名改动时应同步修改或清空此字段。
- 多位作者用顿号分隔。项目名称和作者名单超过内容列宽时自动换行，续行与内容列左对齐。连续且没有断点的长英文标识符建议改用简写。

可在 [metadata.tex](metadata.tex) 中替换对应定义，例如

```text
\newcommand{\doctitle}{基于多传感器融合的移动机器人自主定位与路径规划}
\newcommand{\doccovertitle}{基于多传感器融合的\\移动机器人自主定位与路径规划}
\newcommand{\docshorttitle}{移动机器人定位与路径规划}
\newcommand{\docauthor}{张三、李四、王小明}
```

## 自动目录

目录标题和章名用华文楷体，节名和小节名用华文仿宋，编号和页码用 Times New Roman。条目与页码都可点击。目录页脚居中显示 10.5 pt 深灰色（`#555555`）小写罗马页码。续页标题用 12.5 pt 华文楷体，沿用主标题的玫瑰粉（`#B84D72`）。正文从 1 开始。

目录左右页边距各 35 mm，上下各 25 mm。各级编号栏设置最小宽度，遇到较长编号时自动加宽，换行后与标题文字对齐。可在 [styles/contents.sty](styles/contents.sty) 中调整目录版心、字号和行距。目录结束后自动恢复正文页边距。

在 [metadata.tex](metadata.tex) 末尾的 `\ReportNavigation` 中设置目录和 PDF 导航。层级从 0 开始，依次对应章（3）、节（3.2）、小节（3.2.1）和更细一级的标题（3.2.1.1）。

| 设置 | 默认值 | 用法 |
| --- | --- | --- |
| `toc` | `auto` | 默认仅正式模式显示主目录，`true` 强制显示，`false` 强制隐藏。正文书签独立保留 |
| `toc-depth` | `2` | 纸面目录收录到哪一级，可选 0～2 |
| `list-figures` | `false` | 设为 `true` 时自动生成插图目录 |
| `list-tables` | `false` | 设为 `true` 时自动生成表格目录 |
| `list-listings` | `false` | 按代码块的题注生成代码清单目录 |
| `list-algorithms` | `false` | 按 `ReportAlgorithm` 的题名生成算法目录 |
| `list-symbols` | `false` | 按 [symbols.tex](frontmatter/symbols.tex) 生成数学符号表 |
| `list-acronyms` | `false` | 按 [acronyms.tex](frontmatter/acronyms.tex) 生成缩略语表 |
| `bookmarks-depth` | `3` | PDF 书签收录到哪一级，可选 0～3 |
| `bookmarks-open-level` | `0` | 打开时书签显示到哪一级，可选 0～3。默认只显示顶层，读者可手动展开下级 |
| `header-links` | `true` | 启用正文页眉中的导航链接。设为 `false` 只显示文字 |

例如，长报告只需将 `toc-depth` 改为 `1`，纸面目录就只列章和节，PDF 书签仍保留更细的标题。若希望打开时直接看到各节，再将 `bookmarks-open-level` 改为 `1`。阅读器可能沿用自己的书签显示偏好。

请保留主文件中的 `\input{frontmatter/contents}`。正式模式的页眉短题名返回主目录，章名返回所示章开头。无主目录时仅章名可点击。汇报模式的短题名默认返回正文首页，有主目录时返回主目录。笔记模式可用 PDF 书签导航。

### PDF 书签自动分组

封面和正文各章保持顶层。主目录与实际生成的辅助目录、符号表、缩略语表合计至少两项时，归入“前置内容”。附录有两章及以上时，归入“附录”。每组独立判断，只有一项时直接显示该项，空组不显示。点击组名可跳到组内第一项。

分组只改变 PDF 书签树，纸面目录、文档编号和页码保持原样。`bookmarks-depth` 仍按章、节等标题层级筛选，分组不占用收录深度。`bookmarks-open-level` 按书签树的实际层级生效，默认值 `0` 折叠分组，改为 `1` 可在打开时显示组内第一层。更改目录开关或增删附录后，用 XeLaTeX 编译两遍，若有重新编译提示则继续编译至稳定。

### 前置页与续页

各页可以分别启用，顺序为主目录、插图目录、表格目录、代码清单目录、算法目录、数学符号表、缩略语表。每一类另起一页，连续使用小写罗马页码。各自的第二页起，页眉自动显示“目录（续）”“插图目录（续）”等标题。启用的非空列表均有独立的 PDF 书签，主目录开启时也会列出对应入口。

插图和表格的编号、题名与页码由正文的 `\caption` 自动生成。点击题名或页码可跳转到正文题注。长题注可用方括号指定目录短题名，例如在 `figure` 环境里写

```text
\caption[理论位移曲线]{6 m 算例的理论位移曲线，虚线标出两次切换时刻}
```

代码块使用 `listings` 宏包。设置 `caption` 后，代码按章编号，开启代码清单目录后可从题名或页码跳转。设置 `nolol=true` 可将个别代码块排除在目录外。

```text
\begin{lstlisting}[language=Python,caption={计算峰值速度},label={lst:peak}]
peak_speed = min(speed_limit, (acceleration * distance) ** 0.5)
\end{lstlisting}
见\CodeRef{lst:peak}。
```

没有对应条目时，编译稳定后自动省略该目录。索引文件 `.lof`、`.lot`、`.lol`、`.loa` 与其他辅助文件一起保存在 `.build/`。修改设置后用 XeLaTeX 编译两遍。首次生成多页目录、增删整类题注或改变目录页数时，如果日志仍提示重新编译，请再编译一次以更新主目录页码和书签。

### 数学符号表与缩略语表

启用 `list-symbols` 后，在正文写 `\ReportSym{v_p}` 就能跳到符号表中对应的一行。点击表中符号可返回正文第一次用这个命令标记的位置。参数应与 `\ReportSymbol` 的第一个参数写法一致，每个符号定义一次。关闭符号表或没有匹配项时，仍照常排出数学符号。普通公式里的变量不会自动加链接。

在 [symbols.tex](frontmatter/symbols.tex) 和 [acronyms.tex](frontmatter/acronyms.tex) 中逐行维护定义，按填写顺序排版。符号直接写数学表达式，第四项为代码变量原文，可含下划线，未定义时写 `{}`。缩略语文件中的机器人术语为示例，请按实际报告替换。

```text
% frontmatter/symbols.tex
\ReportSymbol{v_p}{规划峰值速度}{m/s}{peakSpeed}
\ReportSymbol{a}{加速度幅值}{m/s\(^2\)}{}

% frontmatter/acronyms.tex
\ReportAcronym{MPC}{Model Predictive Control}{模型预测控制}
```

这两张表会在跨页时重复表头，不占用正文的表格编号。清空条目后不生成相应页面。仅使用 XeLaTeX，无需额外运行索引程序。

## 正文写法

在 [metadata.tex](metadata.tex) 的 `\ReportBody` 中统一调整正文。封面和目录使用各自的字号、行距和页边距。

| 设置 | 默认值 | 用途 |
| --- | --- | --- |
| `chapter-mode` | `continuous` | 短章可接排。改用 `newpage` 会排完上一章浮动图表，再从新页开章。附录始终另起一页 |
| `chapter-lines`、`section-lines` | 12、5 | 以正文行高为单位检查页尾余量，不足时提前分页。长标题自动悬挂对齐 |
| `chapter-tracking` | .04em | 只增加章标题的中文字间距，设为 `0em` 可取消 |
| `line-spread`、`indent`、`paragraph-skip` | 1.23、2、.25em | 行距倍率、首行缩进字数、段间距 |
| `list-skip`、`item-skip` | .30em、.15em | 列表前后附加间距、条目间距。支持项目、编号和说明列表 |
| `display-skip` | .60em | 独立公式上下间距，短行下方适当收紧 |
| `per-mode` | `symbol` | 复合单位使用斜线。改用 `reciprocal` 时以负指数表示分母 |

长章名可以像[第 4 章](examples/完整技术报告/chapters/04-implementation.tex)那样写成 `\chapter[短章名]{完整章名}`。短名用于目录、书签和页眉。页眉过长时自动省略末尾。

连续出现的标题自动收紧间距。用 `\ReportInline{Sample(profile, elapsed)}` 排印函数名和参数，长路径用 `\path{codes/planner.py}`，网址用 `\url{...}`。这些命令允许长串断行，正文里的 `\qty` 保持数值与单位同行。

段首可选用 `ReportDefinition`（定义）、`ReportNote`（说明）、`ReportCaution`（注意）和 `ReportConclusion`（结论）。环境自动排标签，内容直接写普通段落。

```text
\begin{ReportCaution}
采样时间以秒计。传入前应将毫秒换算为秒。
\end{ReportCaution}
```

数值带单位用 `\qty{2}{\metre\per\second}`，单独的单位用 `\unit{\second}`。公式用 `equation` 编号，多行推导可在其内部用 `aligned` 按等号对齐。局部变量说明适合少量符号，第三项无单位时写 `{}`。大量符号可用前置数学符号表。

```text
\begin{equation}
  s=vt . \label{eq:uniform}
\end{equation}
\begin{ReportVariables}
  \ReportVar{s}{匀速段位移}{\metre}
  \ReportVar{v}{速度}{\metre\per\second}
  \ReportVar{t}{匀速时长}{\second}
\end{ReportVariables}
由\EqRef{eq:uniform}求得位移。
```

图表的 `\label` 紧接在 `\caption` 后。用 `\FigRef{fig:profiles}`、`\TabRef{tab:profile}`、`\EqRef{eq:threshold}` 引用时，名称和编号一起链接到对应位置，无需再手写“图”“表”“式”。示例见[第 3 章](examples/完整技术报告/chapters/03-algorithm.tex)和[第 5 章](examples/完整技术报告/chapters/05-usage.tex)。

## 图表、代码与算法

### 三线表与跨页表

短表用 `ReportTabular`，可能跨页的表用 `ReportLongTable`。两者都接收题名、标签、列格式、表头四项，自动绘制三条横线。表头只写一次，末尾不加 `\\`。短表可在方括号里指定宽度，默认占满版心。

```text
\begin{ReportTabular}[.8\linewidth]{行程与理论时长}{tab:time}
  {l F{2}{3}}
  {\textbf{工况} & {时长 (\unit{\second})}}
  [\ReportTableNote{时长保留三位小数。}\ReportSource{按给定的速度与加速度上限计算。}]
  短行程 & 2.828427 \\
  长行程 & 5 \\
\end{ReportTabular}
```

`F{2}{3}` 为两位整数预留空间，显示三位小数，自动舍入和补零。上例显示为 2.828 和 5.000。含负数时可用 `F{-2}{3}`。每列可单独设置精度，源数据保留原值。若只需要按小数点对齐并保留原有位数，可用 `S[table-format=2.3]`。数值列的文字表头用花括号包住。见[第 6 章](examples/完整技术报告/chapters/06-testing.tex)。

表头后的方括号可省略。`\ReportTableNote` 和 `\ReportSource` 可单独或一起使用，长表只在末页显示附注。图注和数据来源放在总图的 `\caption`、`\label` 之后，仍在 `figure` 内。它们不进入图表目录。

```text
\ReportFigureNote[.9\linewidth]{两图使用相同的时间刻度。}
\ReportSource[.9\linewidth]{由理论速度曲线积分得到。}
```

```text
\begin{ReportLongTable}{输入检查}{tab:checks}
  {p{.25\linewidth}p{\dimexpr.75\linewidth-2\tabcolsep\relax}}
  {\textbf{输入} & \textbf{处理方式}}
  行程为负 & 拒绝请求。\\
  行程为零 & 其余参数有效时直接返回完成状态。\\
\end{ReportLongTable}
```

长表直接放在正文中，按行自动分页，续页重复表头并在题名后标注“（续）”。表目录只收录一次。单行需能放在一页内，避免在长表外再套 `table` 或 `minipage`。实际用法见[第 7 章](examples/完整技术报告/chapters/07-limitations.tex)。

### 插入外部图片

将图片放到 `figures/`。先查看[八页插图示例](examples/版式预览/插图排版示例.pdf)，或在[完整技术报告配置](examples/完整技术报告/metadata.tex)的 `\ReportImageSettings` 中把 `image-examples` 改为 `true`，编译后查看[第 9 章](examples/完整技术报告/chapters/09-images.tex)。独立示例从第 1 章编号。第 1～3 页展示单图、双图、网格、等高与裁剪，第 4～5 页为横竖整页图，第 6 页展示标注、局部放大和数据来源，第 7～8 页展示连续组图。

**查找图片**。单图、子图和整页图先按原路径查找，再依次查找 `paths={figures,figures/experiment,figures/comparison}` 中的目录。可省略扩展名，目录内依次尝试 PDF、PNG、JPG、JPEG，SVG 在启用后排最后。路径相对 `main.tex`，不递归搜索。重名或文件名含多个点时建议明确写路径和扩展名。

**单图**。依次填写文件路径、图题和唯一标签。首次提及时用 `\FigRef`，不要手写图号。

```text
行驶方向见\FigRef{fig:aisle}。
\ReportImage{figures/route-1.pdf}{沿主通道行驶}{fig:aisle}
```

**双图**。默认左右并列。将第一行改成 `\begin{ReportImagePair}[columns=1]{通道对比}{fig:lanes}` 即可上下排列。

```text
\begin{ReportImagePair}{通道对比}{fig:lanes}
  \ReportSubImage{figures/route-2.pdf}{纵向通道}{fig:long}
  \ReportSubImage{figures/route-3.pdf}{对角通道}{fig:diag}
\end{ReportImagePair}
见\FigRef{fig:lanes}，其中\FigRef{fig:diag}为对角通道。
```

**四宫格**。按左上、右上、左下、右下的顺序写四张子图。每行以缩放后最高的图片为准，较矮的图片垂直居中，子图题名首行对齐。各子图可独立引用，插图目录只收总图。

```text
\begin{ReportImageGrid}[height=45mm]{行驶方向}{fig:directions}
  \ReportSubImage{figures/route-1.pdf}{向右}{fig:east}
  \ReportSubImage{figures/route-2.pdf}{向上}{fig:north}
  \ReportSubImage{figures/route-3.pdf}{右上}{fig:ne}
  \ReportSubImage{figures/route-4.pdf}{右下}{fig:se}
\end{ReportImageGrid}
```

**三图与多行网格**。`columns` 指定每行的列数，默认为 2。按顺序写任意数量的 `\ReportSubImage`，排满一行自动换行，末行不足时居中。例如 5 张图设置 `columns=3`，就排成上三下二。第 27 张子图从 (aa) 继续编号。

```text
\begin{ReportImageGrid}[columns=3,fit=height]{三条通道}{fig:paths}
  \ReportSubImage{figures/route-2.pdf}{纵向}{fig:path-a}
  \ReportSubImage{figures/route-3.pdf}{右上}{fig:path-b}
  \ReportSubImage{figures/route-4.pdf}{右下}{fig:path-c}
\end{ReportImageGrid}
```

| `fit` | 图片显示方式 | 建议用途 |
| --- | --- | --- |
| `contain`（默认） | 保持比例、显示完整，同排垂直居中 | 曲线、地图、软件界面 |
| `height` | 保持比例，每行以受宽高限制后最矮的图为准，统一高度 | 不同视角的实物、实验场景 |
| `cover` | 保持比例，按指定宽高比从中心裁去边缘，原文件不变 | 只需要看中央区域的照片 |

`fit=cover` 建议同时写 `height`，例如 `[columns=3,fit=cover,height=36mm]`。若有小图且不允许放大，整组的裁剪框将相应缩小。需要保留图例和坐标轴时使用 `contain`。

#### 图片放在哪里

| `placement` | 适合的内容 | 排版规则 |
| --- | --- | --- |
| `near`（默认） | 一般技术插图 | 尽量靠近说明文字，抑制浮到当前页顶部，空间不足时允许后移 |
| `auto` | 位置较灵活的图 | 使用常规 `htbp` 浮动规则 |
| `here` | 操作步骤截图 | 先排完积压的浮动体，按源码顺序插入，当前页放不下时整组换页 |
| `page` | 单独展示的架构图 | 清空浮动队列并另起一页，图文块垂直居中，之后另起一页 |
| `landscape` | 横向整页图 | 旋转整页，页眉、页码和题注随图旋转，下一页恢复纵向 |

```text
\ReportImage[placement=here,width=.75\linewidth]{figures/route-1.pdf}{操作路径}{fig:step}
\ReportImage[placement=page,height=.8\textheight]{figures/route-2.pdf}{纵向路径}{fig:full}
```

使用 `\ReportPageImage` 可直接以整页版心宽度和 85% 版心高度为上限。默认竖向，横向加 `orientation=landscape`。示例使用矢量 PDF，因此显式允许放大。横向组图可在网格中直接写 `placement=landscape`。

```text
\ReportPageImage[orientation=landscape,allow-upscale=true]
  {figures/route-1.pdf}{主通道}{fig:wide}
\ReportPageImage[allow-upscale=true]
  {figures/route-2.pdf}{纵向通道}{fig:tall}
```

`chapter-barrier = true` 使用 `placeins` 在开章前排完此前待排的浮动体，现有 TikZ 图、表和算法同样受此边界约束。`near` 仍可在章内跨节。若一处需要严格按段落顺序阅读，单独使用 `here`。原位插图可能在页末留下空白。

#### 调整大小

默认完整显示。`width`、`height` 为单张图的宽高上限，按比例缩放时以先达到的限制为准。并排时宽度还受列宽限制。用 `mm`、`cm` 或相对版心的长度，例如 `.8\linewidth`。图片文件本身的白边也计入尺寸。

| `\ReportImageSettings` 配置 | 默认值 | 作用 |
| --- | --- | --- |
| `max-width` | `.90\linewidth` | 单图和上下双图的最大宽度，并排时还要扣除列间距并均分可用宽度 |
| `max-height` | `.45\textheight` | 单图高度上限 |
| `pair-height` | `.30\textheight` | 双图中每张图片的高度上限 |
| `grid-height` | `.25\textheight` | 多列网格中每张图片的高度上限，行数较多时自动预留题名和行距 |
| `column-gap`、`row-gap` | `.03\linewidth`、`9pt` | 列间距与行间距 |
| `allow-upscale` | `false` | 限制到 XeLaTeX 读到的文件自然尺寸。位图的自然尺寸受分辨率元数据影响，不能保证印刷清晰度 |
| `auto-shrink`、`min-scale` | `true`、`.90` | 页末空间可测时允许额外缩小，至多 10% |
| `missing` | `placeholder` | 文件不存在时显示文件路径并在日志中警告，设为 `error` 时编译报错 |

`near` 和 `here` 在插入处估算剩余空间，扣除上下留白后，仅在稍微缩小即可放下时等比缩放整个图文块，包括子图题名和总图题。`min-scale` 相对按列宽和高度限制排好的图文块计算。若缩小幅度超限或页高尚未知，则按原本的排版策略处理。`near` 的最终位置仍由 LaTeX 浮动规则决定。`auto` 和独立页不做页末缩放。要求图题字号严格一致时，对该组写 `auto-shrink=false`。

开发过程中缺图仍保留图号、题名和交叉引用。正式出稿前建议在 `metadata.tex` 中改成 `missing=error`，配合项目的 `-halt-on-error` 阻止生成缺图稿件。

图、子图题名和总图题保持在同一页。图片高度最多取版心高度的 90%，图题另占空间。若手动设得太高，导致整组超过一页，模板会报错提示。请减小该组的 `height` 或拆成两组。命令直接放在段落间，外面不再套 `figure`。

#### 局部裁剪、放大和标注

`crop={左,下,右,上}` 表示保留的矩形区域，取值从 0 到 1。原点在左下角，横坐标向右增加，纵坐标向上增加。同样的坐标可用于 `\ReportZoomImage`。该命令在左图框选，在右图放大，自动派生 `-full` 和 `-detail` 两个标签，允许局部放大。裁剪不改原文件。

```text
\ReportImage[crop={.77,.25,1,.75}]{route-1}{停车工位}{fig:station}
\ReportZoomImage[height=46mm]{route-1}{.77,.25,1,.75}
  {停车点附近的通道}{fig:zoom}
放大区域见\FigRef{fig:zoom-detail}。
```

`marks` 的坐标以裁剪、适配后实际显示的图片为准。`\ReportCallout` 依次填写编号、编号位置和箭头终点。`\ReportMarker` 只标编号，`\ReportArrow` 只画箭头，`\ReportRegion` 画矩形。子图也可单独指定 `crop` 和 `marks`。`note` 和 `source` 用于整图或组图，排在总图题下方。包含英文逗号的参数统一加花括号。

```text
\ReportImage[marks={
    \ReportCallout{1}{.18,.82}{.08,.58}
    \ReportArrow{.82,.18}{.92,.42}
  },note={编号 1 指向起点。},source={通道布局示意图。}]
  {route-1}{工位位置}{fig:stations-demo}
```

#### 跨页连续组图

`ReportImageSeries` 按列数和每页行数分组。第一组按原位图排版，放不下时整组后移，之后每组另起一页。续页重复图题并标“（续）”，子图连续编号，插图目录只收录一次。每组都要能放进一页，长题注可减小 `rows-per-page` 或 `height`。`note`、`source` 会随总图题重复。

```text
\begin{ReportImageSeries}[columns=1,rows-per-page=2,height=66mm]
    {三种行驶方向}{fig:series-demo}
  \ReportSubImage{route-1}{横向}{fig:frame-a}
  \ReportSubImage{route-2}{纵向}{fig:frame-b}
  \ReportSubImage{route-3}{对角方向}{fig:frame-c}
\end{ReportImageSeries}
```

#### 图片草稿

在 `\ReportImageSettings` 中设置 `draft=true`，或给某张图加该选项。外部图片按原尺寸读取并显示文件名和图框，保留图号、题注和目录，不绘制图内标注。正文原有 TikZ 绘图仍会照常生成。草稿仍需源文件来确定尺寸。出稿前恢复 `draft=false`，再运行分辨率检查。

#### 可选工具与 SVG

常规 XeLaTeX 编译不需要 Python 或 `shell-escape`。只有 SVG 转换和位图分辨率检查使用 [tools/images.py](tools/images.py)。在技术模板目录运行，首次使用或清空 `.build/` 后按需安装 PyMuPDF。

```powershell
python -m pip install --target .build/image-tools pymupdf
python tools/images.py svg
```

转换默认递归读取 `figures/` 的 SVG，在 `.build/svg/` 中按相对路径写入矢量 PDF。也可以执行 `python tools/images.py svg figures/experiment/track.svg` 仅处理一个文件。新增或修改 SVG 后重新转换，再用 XeLaTeX 编译。缺失或早于源文件的缓存会触发提醒。复杂滤镜、外部引用和特殊字体请对照原图检查。示例章默认使用预先导出的 PDF，设 `svg=true` 时改为读取 SVG 对应的缓存。

```text
\ReportImage[svg=true]{track.svg}{跟踪轨迹示意}{fig:tracking}
```

#### 按成稿尺寸检查位图

```powershell
python tools/images.py check main.pdf --min-ppi 200
```

工具按最终 PDF 中每处位图的像素数和实际排版尺寸计算横纵有效 ppi，低于阈值时列出 PDF 页序和图像对象序号。同一文件多次出现会分别检查。默认阈值 200 可调整，矢量路径不计入。返回码 0 表示通过，1 表示发现低分辨率位图，2 表示参数或文件错误。检查只读，不修改报告。

### 子图与科研绘图

图题在下，表题、代码和算法题名在上。短题注居中，长题注换行后与题名对齐。子图使用 `subfigure`，每个子图和总图都在各自的 `\caption` 后写 `\label`。例如，`\FigRef{fig:profiles}` 链接整图，`\FigRef{fig:triangle}` 链接图 1-1(b)。插图目录只显示总图。可直接参考[双图示例](examples/完整技术报告/figures/profiles.tex)。

在 `tikzpicture` 的选项里写 `report plot` 统一图中文字。坐标轴用 `report axis`，关键点和文字标注分别用 `report marker`、`report label`。坐标名称按“物理量、符号、单位”排列。`report main` 为玫瑰粉实线，`report compare` 为赭橙虚线，`report auxiliary` 为灰蓝点划线，`report baseline` 为深灰点线，`report grid` 为浅灰网格。用不同线型区分曲线，便于黑白打印。

### 直接绘制技术图

先看[六页绘图样稿](examples/版式预览/技术绘图示例.pdf)。[完整技术报告配置](examples/完整技术报告/metadata.tex)中把 `\ReportFeatures` 里的 `diagram-examples` 改为 `true`，即可将[示例章](examples/完整技术报告/chapters/10-diagrams.tex)附在正文之后，并自动加载统计绘图功能。首次同时开启多种目录及附录时，若日志仍提示标签变化，再编译一遍。

新建文档已加载 [styles/diagrams.sty](styles/diagrams.sty)，不附带示例章或数据。流程图、架构图等直接可用。需要 `axis` 或 CSV 时设置 `plots=true`。复用某幅图时，复制相应源文件及所需数据到新文档的相同相对路径。每个图文件只写绘制指令，章节负责图题、位置和标签。

```text
\begin{ReportDiagram}[placement=here,width=.85\linewidth]{运动任务的状态转换}{fig:task}
  \input{figures/diagrams/state}
\end{ReportDiagram}
取消任务后返回待命，见\FigRef{fig:task}。
```

`ReportDiagram` 已包含 `tikzpicture` 和题注。位置与外部图片一致，支持 `near`、`auto`、`here`、`page`、`landscape`，可用 `note`、`source` 补充说明与来源。`width`、`height` 是等比缩小的上限。复杂图宜先缩短节点文字、拆分视图或使用横页，避免缩放后字号过小。图内布局由 TikZ 坐标和定位指令决定，需检查连线与标注。已有完整 `tikzpicture` 的单图可改用 `\ReportDrawing[选项]{图题}{标签}{\input{图文件}}`，文件中不要再放 `figure`、图题或标签。

| 页 | 可复用的图源 | 关键样式或操作 |
| --- | --- | --- |
| 1 | [流程图](examples/完整技术报告/figures/diagrams/flow.tex)、[状态机](examples/完整技术报告/figures/diagrams/state.tex) | `report decision` 的左右锚点用于分支，`report initial` 与 `report final` 标出起止状态 |
| 2 | [模块架构](examples/完整技术报告/figures/diagrams/architecture.tex)、[数据流](examples/完整技术报告/figures/diagrams/dataflow.tex) | 借鉴 arc42 分开呈现模块边界与运行关系。架构图按调用方向连线，数据流图在箭头旁写数据名 |
| 3 | [时序](examples/完整技术报告/figures/diagrams/sequence.tex)、[坐标系](examples/完整技术报告/figures/diagrams/frames.tex) | 消息时刻向下增长，坐标系旋转角以度计 |
| 4 | [向量与角度](examples/完整技术报告/figures/diagrams/vector.tex)、[圆弧几何](examples/完整技术报告/figures/diagrams/geometry.tex) | `report projection` 画辅助线，`\ReportAngle` 的三个点按起边、顶点、终边排列 |
| 5 | [多曲线](examples/完整技术报告/figures/diagrams/curves.tex)、[区间带](examples/完整技术报告/figures/diagrams/interval.tex) | `\addplot+` 按线型与点型区分系列。`\ReportBand` 读取[上下界](examples/完整技术报告/data/interval.csv)，不估计统计参数 |
| 6 | [分组柱状图](examples/完整技术报告/figures/diagrams/bars.tex)、[箱线图](examples/完整技术报告/figures/diagrams/boxes.tex) | 柱状图从零起算。箱线图示例显式给出须端、四分位数、中位数与离群点 |

### 引入外部源码

内嵌 `lstlisting` 和外部文件共用配色、行号、自动换行及代码清单目录。`\ReportCode` 的文件路径相对主文件。编译只排印源码，示例文件为 [codes/planner.py](examples/完整技术报告/codes/planner.py)。

```text
\ReportCode[language=Python,firstline=3,lastline=5,firstnumber=3]
  {codes/planner.py}{判断临界行程}{lst:threshold}
见\CodeRef{lst:threshold}。
```

要引入整个文件，只保留 `language=Python`。需要隐藏行号时加 `numbers=none`。复制模板时带上引用的源码文件。

用 `\CodeLineRef{lst:threshold}{4}` 跳到这段代码中标为 4 的行。截取文件时让 `firstnumber` 与 `firstline` 相同，行号就与源文件一致。自动折行不增加行号。修改源码后请核对引用的行号。

### 算法伪代码

`ReportAlgorithm` 使用 `algpseudocode` 语法，输入输出可省略。算法独立按章编号，附录从 A-1 起编。`\AlgRef` 自动生成可点击的“算法 2-1”等引用。算法放在单个浮动体中，较长流程可拆成几个子算法。

```text
\begin{ReportAlgorithm}{计算峰值速度}{alg:peak}
  \Require 行程 \(L\)、加速度幅值 \(a\)、速度上限 \(v_{\max}\)
  \Ensure 峰值速度
  \State \Return \(\min(v_{\max},\sqrt{aL})\)\AlgStepLabel{step:peak}
\end{ReportAlgorithm}
见\AlgStepRef{alg:peak}{step:peak}。
```

在带编号的步骤末尾放 `\AlgStepLabel`，增删前面的步骤后，引用的步号自动更新。引用整段算法仍使用 `\AlgRef{alg:peak}`。实际用法见[第 2 章](examples/完整技术报告/chapters/02-design.tex)和[第 4 章](examples/完整技术报告/chapters/04-implementation.tex)。

## 技术功能与试排

在 [metadata.tex](metadata.tex) 中修改 `\ReportFeatures` 的对应值。默认用原数学字体，关闭绘图扩展、参考文献和示例附录。进入 `examples/完整技术报告/` 复现[专业功能示例](examples/版式预览/专业功能示例.pdf)，将 `plots`、`bibliography`、`examples` 和 `\ReportNavigation` 里的六个 `list-` 开关设为 `true`，按下文的 Biber 流程编译。

### 数学字体与符号

[数学字体对比](examples/版式预览/数学字体对比.pdf) 用相同公式展示 `math-font = classic` 和 `math-font = stix`。前者使用 Computer Modern 和 `amsfonts`。后者需要 `unicode-math` 及 MiKTeX 的 `stix2-otf` 字体包。切换后复查长公式和分页。

| 数学模式中的写法 | 用途 |
| --- | --- |
| `\ReportVec{x}`、`\ReportMat{A}` | 粗斜体向量与矩阵 |
| `\ReportVec{x}\ReportTranspose`、`\ReportMat{A}\ReportInverse` | 转置与逆 |
| `\ReportReal^n`、`\ReportNorm{\ReportVec{x}}_2` | 实向量空间与二范数 |
| `\ReportExpectation{X}`、`\ReportNormal{0}{\sigma^2}` | 期望与正态分布 |
| `\int_0^t v(\tau)\ReportDiff\tau` | 积分与正体微分符号 |

### 多级表头和横向大表

用 `\multirow` 合并行，`\multicolumn` 合并列，`\cmidrule(lr){2-3}` 标出分组范围。横表使用 `multirow` 和 `pdflscape`，无需开启绘图。`ReportWideTable` 独占一个横向页面，沿用表编号、表目录及 `\TabRef`。内容需放得进一页，外层不用再套 `table`。多页数据可按组拆分，或使用竖版 `ReportLongTable`。

```text
\begin{ReportWideTable}{采样结果}{tab:samples}
  \begin{tabular}{ccc}
    \toprule
    \multirow{2}{*}{序号} & \multicolumn{2}{c}{参考状态}\\
    \cmidrule(lr){2-3}
    & 速度 (m/s) & 位移 (m)\\
    \midrule
    0 & 0.0 & 0.000\\
    \bottomrule
  \end{tabular}
\end{ReportWideTable}
```

### 从 CSV 生成曲线和表格

设 `plots = true` 加载 PGFPlots 和 `pgfplotstable`。CSV 第一行写列名，列之间用英文逗号分隔。以下示例以 [profile.csv](examples/完整技术报告/data/profile.csv) 的时间和速度为横纵坐标。

```text
\ReportReadCSV{data/profile.csv}{\ProfileData}
\begin{tikzpicture}
  \begin{axis}[report chart,xlabel={时间 (s)},ylabel={速度 (m/s)}]
    \addplot[report main] table[x=time,y=speed] {\ProfileData};
  \end{axis}
\end{tikzpicture}
```

[附录 B](examples/完整技术报告/chapters/appendix-analysis.tex) 用 `\pgfplotstabletypeset` 把同一批数据排成横表，按列设置小数位数。要查看这组示例需同时启用 `examples` 和 `plots`。数据为理论计算值。

### 参考文献

设 `bibliography = true`，在 [references.bib](references.bib) 维护条目。正文用 `\cite{autoware-pursuit,nav2-pursuit}` 引用。模板通过 `biblatex` 按首次引用顺序编号，在附录之后列出引用的文献，并生成目录项和书签。没有引用时，编译稳定后省略文献页。

LaTeX Workshop 选择 `XeLaTeX → Biber → XeLaTeX × 2`。命令行从待编译的 `main.tex` 所在目录运行，在第一遍 XeLaTeX 后执行 `biber --output-directory=.build main`，再编译两遍 XeLaTeX。关闭文献功能时沿用默认的两遍 XeLaTeX。

## 附录

在[完整技术报告配置](examples/完整技术报告/metadata.tex)中设 `examples = true` 启用[采样核对示例](examples/完整技术报告/chapters/appendix-sampling.tex)与[状态计算示例](examples/完整技术报告/chapters/appendix-analysis.tex)。正式写作时，在 `\ReportPrintReferences` 之前添加附录。

整份报告只写一次 `\appendix`。每个附录文件从 `\chapter{标题}\label{app:...}` 开始，在主文件中按顺序追加 `\input`。每份附录另起一页，沿用正文页码。附录按 A、B 排列，节编号为 A.1、A.2，各类图、表、公式和代码分别从 A-1 起编。主目录、PDF 书签和页眉沿用正文的导航设置。引用示例可写 `附录~\ref{app:sampling}`。

## 版式与资源

| 入口 | 负责内容 |
| --- | --- |
| [styles/theme.sty](styles/theme.sty) | 全文字体、玫瑰粉主题、图线颜色和表格字号 |
| [styles/body.sty](styles/body.sty) | 正文配置、分页、列表、段首标签、单位、变量说明和交叉引用 |
| [styles/contents.sty](styles/contents.sty) | 各类目录、符号表、缩略语表与续页样式 |
| [styles/modes.sty](styles/modes.sty) | 模式选择、可选字段处理、汇报与笔记的首页题名、章标题和页眉 |
| [styles/management.sty](styles/management.sty) · [tools/check_release.py](tools/check_release.py) | 修订记录、元数据同步、状态、水印和按需发布检查 |
| [styles/layout.sty](styles/layout.sty) | 页边距、页眉页脚、标题层级、导航配置解析和章内编号 |
| [styles/technical.sty](styles/technical.sty) | 题注、三线表、跨页表、子图、代码和伪代码 |
| [styles/diagrams.sty](styles/diagrams.sty) | 原生技术图、节点与连接线、几何标注、科研绘图样式与区间带 |
| [styles/images.sty](styles/images.sty) | 图片网格、等高与裁剪、页末缩放、整页图、缺图处理和跨章控制 |
| [styles/image-tools.sty](styles/image-tools.sty) | 搜索路径、局部选区、标注、跨页组图、草稿及 SVG 缓存 |
| [styles/features.sty](styles/features.sty) | 数学字体与符号、横向表格、PGFPlots 和 CSV 读入 |
| [styles/references.sty](styles/references.sty) | 文献库加载、引用格式与文献页 |
| [styles/outline.sty](styles/outline.sty) | 按实际生成的前置页和附录章组织 PDF 书签，沿用 XeLaTeX 的 hyperref 书签记录 |
| [styles/cover.sty](styles/cover.sty) | 封面独立页边距、标题自适应、字段换行、横线与留白 |
| [frontmatter/cover.tex](frontmatter/cover.tex) | 独立封面，默认仅正式模式启用 |
| [frontmatter/contents.tex](frontmatter/contents.tex) | 自动目录及正文页码切换 |
| [figures/](figures/) | 正文使用的 TikZ 图，以及可选插图章的四张路径示意图 |

默认使用 A4 单面、12 pt 基础字号和 2.5 cm 页边距。章节分页由 [metadata.tex](metadata.tex) 中的 `chapter-mode` 控制。

主文件用 `\ReportBodyStyle` 切换到华文仿宋正文，中文强调字用楷体。章、节、小节标题用华文楷体，依次为玫瑰粉、深玫瑰色和近黑色。正式模式的三级字号为 18、15、13 bp，汇报为 16、14、12 bp，笔记为 15、13、12 bp。正式模式页眉左侧为深灰色仿宋短题名，右侧为深玫瑰色楷体章名，下方保留 0.35 pt 浅粉色细线。

在 [styles/theme.sty](styles/theme.sty) 中，章标题和示例曲线的 `ReportPrimary` 沿用封面主色。节标题和页眉章名使用 `ReportAccent`（`#853953`），页眉分隔线使用 `ReportHeadRule`（`#DCA6B9`）。交叉引用、文献引用和网址使用 `ReportLink`（`#AD4066`），代码与伪代码注释使用 `ReportCodeComment`（`#756174`）。这些色值可分别调整。

封面主标题和字段名使用华文楷体，副标题和字段内容中的中文使用华文仿宋。英文和数字使用 Times New Roman。缺少相应字体时，封面回退到 CTeX 字体集的楷体、仿宋或 LaTeX 默认西文字体。换电脑后需复查断行和分页。

封面主标题与上下横线的颜色分别由 [styles/theme.sty](styles/theme.sty) 中的 `CoverTitleColor`、`CoverTopRule` 和 `CoverBottomRule` 控制。封面四边默认各留 25 mm，封面结束后恢复正文的页面设置。

## 模板版本

报告版本由 `metadata.tex` 中的 `\docversion` 控制。模板本身的版本在 [styles/layout.sty](styles/layout.sty) 中由 `\ReportTemplateVersion` 定义，写入 PDF 属性的“创建程序”（Creator），不占用封面。发布新版模板时同步更新 [变更记录](CHANGELOG.md)。日常编写报告只改报告版本。

## 独立编译

复制整个技术模板目录即可，无需上级目录中的参考资料或另一套模板。使用较新的 MiKTeX 或 TeX Live，编译器选 XeLaTeX。示例使用 CTeX、AMS 数学、TikZ、booktabs、tabularx、longtable、listings、geometry、fancyhdr 和 hyperref。正文还使用 siunitx 3、enumitem、needspace 和 truncate。

长标识符与网址断行使用 xurl。题注与算法还需要 caption（含 subcaption）、newfloat 和 algorithmicx（含 algpseudocode）。无需开启 shell-escape 或另装代码着色程序。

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
