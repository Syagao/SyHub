# 目录和构建流程

[返回索引](INDEX.md)

项目根目录包含两套独立的 LaTeX 源码和一份共享的 [VS Code 工作区配置](../.vscode/settings.json)。编译时以所选主文件的目录为工作目录。

| 路径 | 职责 |
| --- | --- |
| [技术模板/main.tex](../技术模板/main.tex) | 使用 `ctexrep`，依次载入元数据、样式、封面、前置页和八章正文，末尾预留[附录示例](../技术模板/chapters/appendix-sampling.tex) |
| [技术模板/metadata.tex](../技术模板/metadata.tex) | 集中填写封面信息、页眉短标题、PDF 元数据和[目录导航选项](interfaces.md#技术模板目录与导航) |
| [frontmatter/cover.tex](../技术模板/frontmatter/cover.tex) · [frontmatter/contents.tex](../技术模板/frontmatter/contents.tex) | 前者组织题页与字段顺序，后者按开关生成各类列表，并切换页边距和页码体系 |
| [frontmatter/symbols.tex](../技术模板/frontmatter/symbols.tex) · [frontmatter/acronyms.tex](../技术模板/frontmatter/acronyms.tex) | 作者维护的符号与缩略语定义，按填写顺序排版 |
| [styles/cover.sty](../技术模板/styles/cover.sty) · [styles/theme.sty](../技术模板/styles/theme.sty) | 封面布局及共用字体、颜色。调整主题时一起复查封面和目录 |
| [styles/layout.sty](../技术模板/styles/layout.sty) | 解析导航设置，管理正文布局、页眉链接、附录与章内编号、PDF 属性 |
| [styles/contents.sty](../技术模板/styles/contents.sty) | 目录版心、三级条目、辅助列表、续页页眉与罗马页脚 |
| [styles/outline.sty](../技术模板/styles/outline.sty) | 用 `.aux` 记录实际入口，在 XeLaTeX 的 `hyperref` 驱动读取 `.out` 时组织书签。升级宏包后复查分组与跳转 |
| [技术模板/chapters/](../技术模板/chapters/) · [技术模板/figures/](../技术模板/figures/) | 每章一个文件，正文通过相对路径引用速度、位移两幅 TikZ 图 |
| [工程模板/main.tex](../工程模板/main.tex) | 仍为独立的 `ctexart` 中文与公式测试稿 |
| 各模板的 `.build/` | 编译器和文献工具的工作文件、预览 PDF 与 SyncTeX 定位数据 |
| 各模板的 `main.pdf` | 成功编译后复制到源码旁的交付文件 |
| `.agents/skills/` | 本地工具说明与配套资源，当前两个入口均未引用其中的模板 |
| [AGENTS.md](../AGENTS.md)、[docs/](INDEX.md) | 项目协作约定和知识库 |

## 从保存到交付

1. 以项目根目录打开 VS Code，LaTeX Workshop 在保存时调用默认编译方案。
2. XeLaTeX 读取所选 `main.tex`，在同级的 `.build/` 中写入 PDF、引用、日志及定位数据。第二遍读取第一遍的引用信息。
3. 插件使用 `.build/main.pdf` 预览，并从同一目录读取 `main.synctex.gz`。
4. 最后一步 `copy-pdf` 把 PDF 复制到所选模板的根目录。若编译提前失败，根目录可能仍保留上次成功的 PDF。

两套模板共享工作区配置，源码之间目前没有依赖。将某个模板单独复制出去后，工作区的自动编译与复制步骤不会随之继承。
