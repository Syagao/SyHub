# 编译与接口

[返回索引](INDEX.md)

## 新建与写作

| 当前所在位置 | 新建方式 |
| --- | --- |
| 仓库根目录 | VS Code 运行[任务](../.vscode/tasks.json)“LaTeX 新建文档”，或执行 `python tools/new_document.py "定位设计" --mode technical`。默认生成在仓库的 `文档/` 下 |
| 仓库内的 `技术模板/` | 执行 `python ../tools/new_document.py "联调周报" --mode report --output 文档`，输出到模板内的 `文档/` |
| 只有单独复制的模板 | 解压 [空白技术文档](../技术模板/examples/空白技术文档.zip)、[日常汇报](../技术模板/examples/日常汇报.zip)或[技术笔记](../技术模板/examples/技术笔记.zip)，修改作者、题名和固定日期后重新编译 |

[生成器](../tools/new_document.py)使用 Python 3.9 或以上版本。`--mode` 可选 `technical`、`report` 或 `note`。默认作者为 Syagao，更新日期为创建当天，初始状态为草稿。新稿从 `chapters/01-main.tex` 开始，按章在 `main.tex` 载入。新稿保留排版功能，未载入原模板的插图、绘图和附录示例章。复用示例时一并复制所需资源。

在 `技术模板/` 内使用 [`$write-mylatex-report`](../技术模板/.agents/skills/write-mylatex-report/SKILL.md)。从仓库根目录可直接指定该文件。编辑 LaTeX 时输入 `ml` 调出[代码片段](../.vscode/mylatex.code-snippets)，用 `Tab` 切换字段。常用命令见[速查表](../技术模板/速查手册.md)，效果见[使用手册](../技术模板/使用手册/main.pdf)。

## 文档模式与首页

在 [metadata.tex](../技术模板/metadata.tex) 开头修改 `\ReportMode` 的值。三种模式共用 [main.tex](../技术模板/main.tex) 和章节文件。下表列出没有单独覆盖时的默认行为。

| 值 | 题名与目录 | 正文页眉 | 样稿 |
| --- | --- | --- | --- |
| `technical`（默认） | 独立封面，主标题 27.5 bp，显示主目录 | 短题名和章名 | [正式文档](../技术模板/main.pdf) |
| `report` | 居中题名 22 bp，可带副标题，无主目录 | 正文第 2 页起显示短题名 | [日常汇报](../技术模板/examples/日常汇报示例.pdf) |
| `note` | 左对齐题名 18 bp，省略副标题，无主目录 | 无 | [轻量笔记](../技术模板/examples/轻量笔记示例.pdf) |

- **覆盖顺序**。同名选项先看 `\ReportOverrides`，其次看 `\ReportModeOptions` 中当前模式的一行，最后沿用模式预设及 `\ReportNavigation`、`\ReportBody` 的设置。切换模式后单篇覆盖仍生效，清空为 `{}` 即恢复。支持的键见[覆盖示例](../技术模板/README.md#只调整一种模式或当前文档)。
- **首页导读**。`\docabstract` 和 `\docconclusion` 分别填写摘要与主要结论，默认留空。填入后显示在正文首页，使用简洁题名时紧跟题名区。可用 `abstract=false` 或 `conclusion=false` 暂时隐藏。参见[单页汇报](../技术模板/examples/单页汇报示例.pdf)。
- **题名与页边距**。`title-size` 设置起始字号。简洁题名超宽时先缩到 90%，仍超宽则自动换行。高度随内容调整。`margin` 控制正文四边，默认 25 mm，封面和目录保留各自版心。
- **正文页码**。`page-number=auto` 根据上一遍整份 PDF 的实际总页数判断，仅单页时隐藏。封面和目录计入总页数。`show` 和 `hide` 强制显示或隐藏正文页码。切换模式或增删页面后编译两遍。

## 技术模板封面

在 [metadata.tex](../技术模板/metadata.tex) 填写内容。`\docauthor` 当前为 `Syagao`，同时用于页面署名和 PDF 作者属性。完整示例见[封面填写与换行](../技术模板/README.md#正式技术文档的封面填写与换行)。

- `\doctitle` 为完整题名，`\docshorttitle` 为页眉短标题。`\doccovertitle` 留空时，正式封面默认依次试排 27.5、25、23 bp，再平衡分行。调整 `title-size` 后三档等比例变化。需要保留术语完整时，在 `\doccovertitle` 中填写带 `\\` 的题名，只影响封面。改题名后同步修改或清空该字段。
- 副标题和各信息行留空时自动隐藏。七行按文档编号、文档类型、所属项目、作者、文档版本、文档状态、更新日期排列。全部留空时两条横线也会隐藏。多人署名用顿号分隔，长项目名及作者名单的续行与内容列左对齐。
- `\docdate` 默认使用固定日期。启用[修订同步](#修订与交付)后，版本和日期取末条记录。封面显示报告版本 `\docversion`。模板版本由 [layout.sty](../技术模板/styles/layout.sty) 的 `\ReportTemplateVersion` 写入 PDF 创建程序属性，发布模板新版本时同步[变更记录](../技术模板/CHANGELOG.md)。

## 技术模板目录与导航

修改 [metadata.tex](../技术模板/metadata.tex) 中的 `\ReportNavigation`。保留主文件里的 `\input{frontmatter/contents}`，它还负责恢复正文页边距和页码。版式约定见[目录定稿](decisions.md#技术模板目录定稿)。

| 选项 | 默认值 | 使用说明 |
| --- | --- | --- |
| `toc` | `auto` | 仅正式模式默认生成主目录。`true` 或 `false` 可强制开关，关闭后仍可使用 PDF 书签和其他列表 |
| `toc-depth` | `2` | 纸面目录可选 0～2，分别到章、节、小节 |
| `bookmarks-depth` | `3` | 书签可选 0～3，第 3 级可定位到 3.2.1.1 |
| `bookmarks-open-level` | `0` | 可选 0～3，默认仅显示顶层。设为 1 时展开第一层分组和章节，实际显示受阅读器偏好影响 |
| `header-links` | `true` | 完整页眉的短题名返回主目录，无目录时取消该链接，章名返回对应章节。简短页眉的题名返回主目录，无目录时返回正文首页 |
| `list-figures`、`list-tables`、`list-listings`、`list-algorithms` | 各为 `false` | 分别按图、表、代码和算法题注生成目录，索引文件为 `.lof`、`.lot`、`.lol`、`.loa` |
| `list-symbols`、`list-acronyms` | 各为 `false` | 分别读取[符号定义](../技术模板/frontmatter/symbols.tex)和[缩略语定义](../技术模板/frontmatter/acronyms.tex)。手动维护条目，空表省略，跨页重复表头 |

前置页依次为可选修订记录、主目录、插图目录、表格目录、代码清单目录、算法目录、数学符号表、缩略语表。各项独立开关，编译稳定后略去空列表。开启符号表后，`\ReportSym{v_p}` 跳到匹配的 `\ReportSymbol` 条目，点击表中符号返回正文首次标记处。普通公式里的变量不会自动加链接。见[填写示例](../技术模板/README.md#数学符号表与缩略语表)。

**附录按需加入**。在 [main.tex](../技术模板/main.tex) 末尾启用一次 `\appendix`，随后每个附录用一个 `\input` 载入一个章文件。各附录另起一页，页码接续正文，章号为 A、B，节号为 A.1、A.2。图、表、公式、代码各自从 A-1 开始编号。详见[附录示例](../技术模板/README.md#附录)。

## 正文与专业功能

| 写作任务 | 配置与示例 |
| --- | --- |
| 章节和段落 | `\ReportBody` 管理间距、分页预留行数、标题字距和单位。`chapter-mode=continuous` 默认允许接排，`newpage` 从第二章起另起一页。首章可紧跟题名和导读，附录始终另起一页 |
| 说明与推导 | [正文写法](../技术模板/README.md#正文写法)涵盖定义、说明、注意、结论、变量说明与单位。图、表、公式分别用 `\FigRef`、`\TabRef`、`\EqRef` 引用 |
| 表格与图题 | [三线表和长表](../技术模板/README.md#三线表与跨页表)支持重复表头、按列控制精度和小数点对齐。另有[多级表头与横表](../技术模板/README.md#多级表头和横向大表)、图表注释和数据来源 |
| 代码与伪代码 | `\ReportCode` 导入[外部源码](../技术模板/codes/planner.py)，`\CodeLineRef` 按行号引用，改动源码后需复查。`ReportAlgorithm` 按章编号，用 `\AlgStepLabel` 标记步骤，`\AlgStepRef` 跟随步号变化。见[算法示例](../技术模板/README.md#算法伪代码) |
| 数学字体与绘图 | `\ReportFeatures` 默认 `math-font=classic`，可选 `stix`，见[字体对比](../技术模板/examples/数学字体对比.pdf)。`plots=true` 启用 PGFPlots 和 [CSV 绘图与读表](../技术模板/README.md#从-csv-生成曲线和表格) |
| 附录与文献 | `examples=true` 追加两章示例附录。`bibliography=true` 启用 [references.bib](../技术模板/references.bib)，按首次引用顺序编号，有引用时在附录后输出参考文献，生成目录项和书签。需选下方 Biber 方案 |

PGFPlots 扩展、示例附录与文献默认关闭。复现[专业功能示例](../技术模板/examples/专业功能示例.pdf)时，打开这三项及六个 `list-` 开关，按 [Biber 方案](#vs-code-工作区)编译。

## 原生技术绘图

- 在 `ReportDiagram` 中直接写 TikZ 指令或载入图源，已有完整 `tikzpicture` 时用 `\ReportDrawing`。两者共用图片位置、宽高上限、页末缩放、题注、图号和引用。外部图片的裁剪与草稿开关不作用于原生图。
- 流程、架构、数据流、状态机、时序、坐标系和几何标注默认可用。曲线、误差带、柱状图及箱线图在 `\ReportFeatures` 中设 `plots=true`。`\ReportBand` 读取作者提供的上下界，示例数据不代表实测。
- 完整模板在 `\ReportFeatures` 设 `diagram-examples=true`，自动加载 PGFPlots 并追加[绘图章](../技术模板/chapters/10-diagrams.tex)。见[六页样稿](../技术模板/examples/技术绘图示例.pdf)和[命令示例](../技术模板/README.md#直接绘制技术图)。

## 外部图片

使用 `\ReportImageSettings` 设置通用规则，单组图片可单独覆盖。`image-examples=true` 在正文追加[第九章](../技术模板/chapters/09-images.tex)，不依赖附录开关。参见[独立插图样稿](../技术模板/examples/插图排版示例.pdf)。

- **选布局**。单图用 `\ReportImage`，双图用 `ReportImagePair`，设置 `columns=1` 改为上下排列。多图用 `ReportImageGrid` 配合 `columns`，跨页组图用 `ReportImageSeries`。详见[插图写法](../技术模板/README.md#插入外部图片)。
- **选位置**。`placement=near` 默认就近排，允许后移。`here` 按源码顺序插入，放不下则整体换页。`auto` 允许常规浮动，`page` 与 `landscape` 分别用于纵向、横向整页图。默认开章前排完积压的浮动体。
- **调尺寸**。默认 `fit=contain` 等比完整显示，不放大小图。`fit=height` 统一行内高度，`fit=cover` 居中裁剪。`near` 和 `here` 会检查页末余量，图文块最多额外缩小 10%。如需禁止页末额外缩小，设 `auto-shrink=false`。
- **核对文件**。相对 `main.tex` 先找原路径，再按 `paths` 搜索。默认支持 PDF、PNG、JPG 和 JPEG。开发时缺图显示占位，交付前可设 `missing=error` 并保持 `draft=false`。局部裁剪、放大与编号见[标注示例](../技术模板/README.md#局部裁剪放大和标注)。
- **按需使用工具**。使用 SVG 时设 `svg=true`，新增或修改源图后从技术模板目录执行 `python tools/images.py svg`，缓存位于 `.build/svg/`。成稿位图检查可用 `python tools/images.py check main.pdf --min-ppi 200`。两项需要 PyMuPDF，见[安装与转换](../技术模板/README.md#可选工具与-svg)。

## 修订与交付

在 `metadata.tex` 的 `\ReportManagement` 中，`revisions=true` 显示非空修订页，`sync-revision=true` 取[修订文件](../技术模板/frontmatter/revisions.tex)最后一条的版本与日期。两项默认关闭且独立。`watermark` 默认 `off`，`auto` 按草稿状态或内部资料密级显示。`\docclassification`、`\docsoftware`、`\doccommit` 分别记录密级、适用软件和提交号，发布前也要核对 PDF 属性。详见[修订与发布管理](../技术模板/README.md#修订记录与发布管理)。

从目标文档目录执行，先确认选中的是该文档的 `main.tex`。

| 命令 | 结果 |
| --- | --- |
| `python tools/check_release.py --draft --pdf` | 允许草稿，提示示例残留。检查缺图、缺字、越界及引用等问题，通过后更新同级 PDF |
| `python tools/check_release.py` | [正式检查](../技术模板/tools/check_release.py)要求“正式发布”状态和必要元数据，另查修订、示例残留、水印及图片草稿。不会改状态，加 `--pdf` 才更新成稿 |
| `python tools/export_document.py --output "文档.zip"` | [导出工具](../技术模板/tools/export_document.py)在独立目录重编源码并打包。默认草稿检查，加 `--release` 执行正式检查。已有同名包时换名 |

技术文档的 `technical` 版式与发布状态相互独立。导出时会带入资源目录内符合规则的未引用文件，交付前核对清单。手册导出需从 `技术模板/使用手册/` 运行，避免误打包机器人示例。

## VS Code 工作区

打开包含 [工作区设置](../.vscode/settings.json) 的项目根目录，在目标模板的 `main.tex` 中操作。修改后按 `Ctrl+S` 自动编译，按 `Ctrl+Alt+B` 手动编译，按 `Ctrl+Alt+V` 打开插件预览。

| 适用输入 | 编译次序，成功后均复制 PDF |
| --- | --- |
| 当前两个中文示例 | XeLaTeX 两遍，默认方案 |
| 使用传统 BibTeX 的文档 | XeLaTeX → BibTeX → XeLaTeX 两遍 |
| 使用 Biber 的文档 | XeLaTeX → Biber → XeLaTeX 两遍 |
| 明确支持 pdfLaTeX 的文档 | pdfLaTeX 两遍 |

需切换方案时，在命令面板查找 `LaTeX Workshop: Build with recipe`。技术模板开启文献后选择 `XeLaTeX → Biber → XeLaTeX × 2`。保存时默认执行的两遍 XeLaTeX 不会运行 Biber。工作区另备传统 BibTeX 方案。两种工具均从模板目录运行，辅助文件位于 `.build/`。

## 手动复现默认方案

在 Windows PowerShell 中，从所选模板目录执行。以下命令针对主文件名 `main.tex`，依赖可从 PATH 调用的 XeLaTeX。

```powershell
New-Item -ItemType Directory -Path '.build' -Force | Out-Null
foreach ($pass in 1, 2) {
    xelatex '-output-directory=.build' -synctex=1 -interaction=nonstopmode -file-line-error -halt-on-error main.tex
    if ($LASTEXITCODE -ne 0) { throw "第 $pass 遍编译失败，请检查 .build/main.log" }
}
Copy-Item -LiteralPath '.build/main.pdf' -Destination 'main.pdf' -ErrorAction Stop
```

工作区的复制步骤使用 Windows 的 `xcopy.exe`，上面用 PowerShell 的 `Copy-Item` 完成相同操作。直接运行 `xelatex main.tex` 不会读取 VS Code 的输出目录设置。

## 验证方法

- 检查最后一遍的 `.build/main.log`，关注未定义引用、缺字、内容越界和编译错误。交叉引用仍变化时继续编译并核对。
- 打开 PDF 检查中文、公式、图表和分页。验证双向定位时从源文件打开插件预览。
- 用 `Get-FileHash -LiteralPath '.build/main.pdf','main.pdf'` 核对两份 PDF。哈希一致只说明副本一致，仍需结合本次编译结果判断是否为最新版本。

技术模板的元数据命令只在该模板内使用。两套模板尚未建立统一的模式开关或信息框接口。
