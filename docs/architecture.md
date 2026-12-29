# 目录和构建流程

[返回索引](INDEX.md)

项目根目录包含两套独立的 LaTeX 源码和一份共享的 [VS Code 工作区配置](../.vscode/settings.json)。编译时以所选主文件的目录为工作目录。

| 路径 | 职责 |
| --- | --- |
| [技术模板/main.tex](../技术模板/main.tex) | 使用 `ctexrep`。按需排封面和前置页，调用 `\ReportBodyStyle` 与 `\ReportStart` 后载入概述、技术方案、总结。八章原稿、示例章及附录见[完整技术报告](../技术模板/examples/完整技术报告/main.tex) |
| [技术模板/examples/研发实验/main.tex](../技术模板/examples/研发实验/main.tex) · [示例代码](../技术模板/examples/研发实验/chapters/11-research.tex) | 独立演示实验统计、控制时序与验收。本模板的研发组件由 [research.sty](../技术模板/styles/research.sty) 加载，统计与绘图扩展在 [experiments.sty](../技术模板/styles/experiments.sty) 与 [labplots.sty](../技术模板/styles/labplots.sty) |
| [技术模板/metadata.tex](../技术模板/metadata.tex) · [styles/modes.sty](../技术模板/styles/modes.sty) | 前者集中填写元数据、模式与各组配置，后者解析模式和单篇覆盖，处理题名、首页导读、章标题、页眉和单页页码 |
| [frontmatter/cover.tex](../技术模板/frontmatter/cover.tex) · [frontmatter/contents.tex](../技术模板/frontmatter/contents.tex) | 前者组织题页与字段顺序，后者按开关生成各类列表，并切换页边距和页码体系 |
| [styles/management.sty](../技术模板/styles/management.sty) · [frontmatter/revisions.tex](../技术模板/frontmatter/revisions.tex) | 按需预读修订记录，统一封面、首页与 PDF 属性中的版本和日期，管理水印及发布检查 |
| [frontmatter/symbols.tex](../技术模板/frontmatter/symbols.tex) · [frontmatter/acronyms.tex](../技术模板/frontmatter/acronyms.tex) | 作者维护的符号与缩略语定义，按填写顺序排版 |
| [styles/cover.sty](../技术模板/styles/cover.sty) · [styles/theme.sty](../技术模板/styles/theme.sty) | 封面布局及共用字体、颜色。调整主题时一起复查封面和目录 |
| [styles/layout.sty](../技术模板/styles/layout.sty) | 解析导航设置，管理正文布局、页眉链接、附录与章内编号、PDF 属性 |
| [styles/contents.sty](../技术模板/styles/contents.sty) | 目录版心、三级条目、辅助列表、续页页眉与罗马页脚 |
| [styles/outline.sty](../技术模板/styles/outline.sty) | 用 `.aux` 记录实际入口，在 XeLaTeX 的 `hyperref` 驱动读取 `.out` 时组织书签。升级宏包后复查分组与跳转 |
| [styles/body.sty](../技术模板/styles/body.sty) · [styles/technical.sty](../技术模板/styles/technical.sty) | 正文间距、分页、单位与说明环境，以及表格、图题、代码和算法 |
| [styles/diagrams.sty](../技术模板/styles/diagrams.sty) · [figures/diagrams/](../技术模板/examples/完整技术报告/figures/diagrams/) | 集中定义 TikZ 节点、标注和 PGFPlots 样式。`ReportDiagram` 通过 `images.sty` 的 `\ReportDrawing` 共用插图位置、尺寸和题注 |
| [styles/features.sty](../技术模板/styles/features.sty) · [styles/references.sty](../技术模板/styles/references.sty) | 数学字体、符号、横向页和可选 PGFPlots 功能。文献启用后由 `biblatex` 和 Biber 处理 [references.bib](../技术模板/references.bib) |
| [styles/images.sty](../技术模板/styles/images.sty) · [styles/image-tools.sty](../技术模板/styles/image-tools.sty) · [tools/images.py](../技术模板/tools/images.py) | 外部图片布局、查找与标注。Python 工具只用于可选的 SVG 预转换和成稿位图分辨率检查 |
| [chapters/](../技术模板/chapters/) · [figures/](../技术模板/figures/) · [codes/](../技术模板/codes/) · [data/](../技术模板/data/) | 每章独立成文件。写作资源目录初始为空，示例图片、源码和 CSV 均放在对应示例目录 |
| [examples/](../技术模板/examples/) | 独立样稿和三种起始包。编译主模板不会刷新这些文件 |
| [tools/new_document.py](../tools/new_document.py) · [starters/](../技术模板/starters/) | 仓库生成器复制样式、工具、速查表、VS Code 配置和片段，从 starters 生成三章报告或单文件汇报和笔记。已生成的文档保留创建时的副本 |
| [使用手册/main.tex](../技术模板/使用手册/main.tex) · [手册专用样式](../技术模板/使用手册/styles/guide.sty) | 独立文档，十三章与两份附录，内含图源、数据和代码。编译及导出均从 `技术模板/使用手册/` 执行 |
| [工程模板/main.tex](../工程模板/main.tex) · [案例样式](../工程模板/styles/case.sty) | 独立的两章工程案例。案例样式负责问题小节、过渡和重点句，标题和检查要点交给记录组件。两套模板各自编译 |
| [工程模板/使用手册/](../工程模板/使用手册/README.md) | 用工程模板的 technical 模式排印，19 章、两份附录。命令和效果共用 chapters/samples/ 中的短例。复制到其他电脑时可单独使用手册源码包。 |
| [工程模板/examples/](../工程模板/examples/) | 七组示例按专题建目录，源码、PDF 和素材就地保存，包括[高级科研绘图](../工程模板/examples/高级科研绘图/main.tex)和[机器人绘图](../工程模板/examples/机器人与嵌入式绘图/main.tex)。示例共用工程模板的样式与前置页，单独复制此目录无法编译。 |
| [工程模板/examples/复现与排查/main.tex](../工程模板/examples/复现与排查/main.tex) · [记录组件](../工程模板/styles/records.sty) | 复现和排查示例。记录组件根据问题标识收集阶段改动、检查要点和复验结果。手动输出过的表不会在文末重复输出 |
| [工程案例生成器](../工程模板/tools/new_case.py) · [起始文件](../工程模板/starters/) | 独立于技术模板。复制样式、入口、配置和写作技能，另外初始化元数据和两章正文。回归检查用 [test_cases.py](../工程模板/tools/test_cases.py) |
| [工程模板/examples/方案对比/main.tex](../工程模板/examples/方案对比/main.tex) · [对比组件](../工程模板/styles/comparison.sty) | 工程方案对比与演进示例。与工程主文档共用 [宏包入口](../工程模板/styles/packages.tex)，单独启用 PGFPlots 并生成自己的 PDF。示例的日志、曲线和指标均为模拟数据 |
| [工程模板/examples/研发实验/main.tex](../工程模板/examples/研发实验/main.tex) · [研发图表](../工程模板/styles/engineering.sty) · [统计组件](../工程模板/styles/statistics.sty) | 时序、信号、局部放大、调用图与时间线。CSV 统计由 XeLaTeX 直接计算，曲线需启用 `plots=true`。日志行标记与引用沿用对比组件。回归测试见 [test_engineering.py](../工程模板/tools/test_engineering.py) |
| 各模板的 `.build/` | 编译器和文献工具的工作文件、预览 PDF 与 SyncTeX 定位数据 |
| 各模板的 `main.pdf` | 成功编译后复制到源码旁的交付文件 |
| `.agents/skills/` | 本地工具说明与配套资源，当前两个入口均未引用其中的模板 |
| [技术模板/.agents/skills/write-mylatex-report/](../技术模板/.agents/skills/write-mylatex-report/SKILL.md) | 技术模板自带的中文研发写作技能，支持从模板目录新建、续写、检查和导出文档 |
| [AGENTS.md](../AGENTS.md)、[docs/](INDEX.md) | 项目协作约定和知识库 |

## 从保存到交付

1. 以项目根目录打开 VS Code，LaTeX Workshop 在保存时调用默认编译方案。
2. XeLaTeX 读取所选 `main.tex`，在同级的 `.build/` 中写入 PDF、引用、日志及定位数据。第二遍读取第一遍的引用信息。
3. 插件使用 `.build/main.pdf` 预览，并从同一目录读取 `main.synctex.gz`。
4. 最后一步 `copy-pdf` 把 PDF 复制到所选模板的根目录。若编译提前失败，根目录可能仍保留上次成功的 PDF。

两套模板[独立维护样式](decisions.md#两套模板独立维护样式)，各自使用本目录的 `styles/` 和 `.vscode/`。生成器新建的文档也自带本地工作区配置。导出 ZIP 保留代码片段，省略工作区设置和写作技能。更新技术模板的研发组件后，可从仓库根目录运行 `python tools/check_template_sync.py`，检查技术模板的手册副本和四份交付包。该工具不读取工程模板。
