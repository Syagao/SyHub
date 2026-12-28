# 目录和构建流程

[返回索引](INDEX.md)

项目根目录包含两套独立的 LaTeX 源码和一份共享的 [VS Code 工作区配置](../.vscode/settings.json)。编译时以所选主文件的目录为工作目录。

| 路径 | 职责 |
| --- | --- |
| [技术模板/main.tex](../技术模板/main.tex) | 使用 `ctexrep`。按需排封面和前置页，调用 `\ReportBodyStyle` 与 `\ReportStart` 后载入八章正文。可分别追加插图示例、技术绘图示例、两章附录和文献 |
| [技术模板/metadata.tex](../技术模板/metadata.tex) · [styles/modes.sty](../技术模板/styles/modes.sty) | 前者集中填写元数据、模式与各组配置，后者解析模式和单篇覆盖，处理题名、首页导读、章标题、页眉和单页页码 |
| [frontmatter/cover.tex](../技术模板/frontmatter/cover.tex) · [frontmatter/contents.tex](../技术模板/frontmatter/contents.tex) | 前者组织题页与字段顺序，后者按开关生成各类列表，并切换页边距和页码体系 |
| [styles/management.sty](../技术模板/styles/management.sty) · [frontmatter/revisions.tex](../技术模板/frontmatter/revisions.tex) | 按需预读修订记录，统一封面、首页与 PDF 属性中的版本和日期，管理水印及发布检查 |
| [frontmatter/symbols.tex](../技术模板/frontmatter/symbols.tex) · [frontmatter/acronyms.tex](../技术模板/frontmatter/acronyms.tex) | 作者维护的符号与缩略语定义，按填写顺序排版 |
| [styles/cover.sty](../技术模板/styles/cover.sty) · [styles/theme.sty](../技术模板/styles/theme.sty) | 封面布局及共用字体、颜色。调整主题时一起复查封面和目录 |
| [styles/layout.sty](../技术模板/styles/layout.sty) | 解析导航设置，管理正文布局、页眉链接、附录与章内编号、PDF 属性 |
| [styles/contents.sty](../技术模板/styles/contents.sty) | 目录版心、三级条目、辅助列表、续页页眉与罗马页脚 |
| [styles/outline.sty](../技术模板/styles/outline.sty) | 用 `.aux` 记录实际入口，在 XeLaTeX 的 `hyperref` 驱动读取 `.out` 时组织书签。升级宏包后复查分组与跳转 |
| [styles/body.sty](../技术模板/styles/body.sty) · [styles/technical.sty](../技术模板/styles/technical.sty) | 正文间距、分页、单位与说明环境，以及表格、图题、代码和算法 |
| [styles/diagrams.sty](../技术模板/styles/diagrams.sty) · [figures/diagrams/](../技术模板/figures/diagrams/) | 集中定义 TikZ 节点、标注和 PGFPlots 样式。`ReportDiagram` 通过 `images.sty` 的 `\ReportDrawing` 共用插图位置、尺寸和题注 |
| [styles/features.sty](../技术模板/styles/features.sty) · [styles/references.sty](../技术模板/styles/references.sty) | 数学字体、符号、横向页和可选 PGFPlots 功能。文献启用后由 `biblatex` 和 Biber 处理 [references.bib](../技术模板/references.bib) |
| [styles/images.sty](../技术模板/styles/images.sty) · [styles/image-tools.sty](../技术模板/styles/image-tools.sty) · [tools/images.py](../技术模板/tools/images.py) | 外部图片布局、查找与标注。Python 工具只用于可选的 SVG 预转换和成稿位图分辨率检查 |
| [chapters/](../技术模板/chapters/) · [figures/](../技术模板/figures/) · [codes/](../技术模板/codes/) · [data/](../技术模板/data/) | 每章独立成文件。TikZ 图、外部图片、Python 示例源码与 CSV 数据按相对路径载入 |
| [examples/](../技术模板/examples/) | 独立样稿和三种起始包。编译主模板不会刷新这些文件 |
| [tools/new_document.py](../tools/new_document.py) · [starters/](../技术模板/starters/) | 仓库生成器复制样式、工具、速查表、VS Code 配置和片段，用起始稿替换示例正文。已生成的文档保留创建时的副本 |
| [使用手册/main.tex](../技术模板/使用手册/main.tex) · [手册专用样式](../技术模板/使用手册/styles/guide.sty) | 独立文档，九章与两份附录，内含图源、数据和代码。编译及导出均从 `技术模板/使用手册/` 执行 |
| [工程模板/main.tex](../工程模板/main.tex) | 仍为独立的 `ctexart` 中文与公式测试稿 |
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

两套模板共享工作区配置，源码之间目前没有依赖。将某个模板单独复制出去后，工作区的自动编译与复制步骤不会随之继承。 生成器新建的文档另带本地工作区配置。导出 ZIP 保留代码片段，省略工作区设置和写作技能。
