# 软件与算法研发技术文档参考库

归档日期 2026-12-27　·　[返回项目知识库](../docs/INDEX.md)　·　[原始文件清单](manifest.json)

这里保留本项目调研过的八组参考资料，供设计 [技术模板](../技术模板/main.tex) 和后续编写部门技术报告使用。中文笔记区分了上游做法和本项目建议。文中的机器人案例用于演示写法，未提供项目实测结果。

## 按任务查阅

- **写方案或准备评审**　读[研发评审](研发评审.md)，从方案摘要、架构图、验收表和短提案中选用所需部分。
- **写软件接口或机器人算法**　读[算法与接口](算法与接口.md)，对照控制器输入输出、参数生效条件和测试记录。
- **设计 LaTeX 模板**　读[排版与章节](排版与章节.md)，查看前置页、自动目录、每章一个文件的示例，以及四份排版 PDF。

## 八组离线资料

| 项目与上游入口 | 类型和首选阅读位置 | 本地直达 | 适用度 |
| --- | --- | --- | --- |
| [01 GitLab](https://handbook.gitlab.com/handbook/engineering/architecture/design-documents/_template/) | 企业设计评审，先明确目标、范围外事项和备选方案 | [设计文档模板](sources/01-gitlab/_template.md) | ★★★★★ |
| [02 arc42](https://arc42.org/overview/) | 软件架构，分开描述模块关系与运行过程 | [可读源码](sources/02-arc42/arc42-template-EN.tex.txt) · [LaTeX 包](sources/02-arc42/arc42-template-EN-withhelp-latex.zip) · [AsciiDoc 包](sources/02-arc42/arc42-template-EN-withhelp-asciidoc.zip) | ★★★★★ |
| [03 Kubernetes KEP](https://github.com/kubernetes/enhancements/blob/master/keps/NNNN-kep-template/README.md) | 技术改进提案，测试计划、验收与回退 | [提案模板](sources/03-kubernetes/README.md) | ★★★★★ |
| [04 Go Proposal](https://github.com/golang/proposal/blob/master/design/TEMPLATE.md) | 简短技术方案，写清取舍、兼容性与未决问题 | [提案模板](sources/04-go/TEMPLATE.md) | ★★★★☆ |
| [05 Autoware](https://autowarefoundation.github.io/autoware_universe/main/control/autoware_pure_pursuit/) | 自动驾驶算法实例，控制器接口与参数定义 | [模块文档](sources/05-autoware/README.md) · [参数文件](sources/05-autoware/pure_pursuit.schema.json) | ★★★★★ |
| [06 ROS 2 Nav2](https://docs.nav2.org/jazzy/configuration_and_development/configuration_guide/controller_plugins/configuring_regulated_pp/) | 机器人导航实例，参数条件、单位和 YAML 配置 | [Jazzy 参数文档](sources/06-nav2/configuring_regulated_pp.md) | ★★★★★ |
| [07 NASA LaTeX](https://github.com/nasa/nasa-latex-docs) | 正式技术报告，封面、修订记录、摘要与目录 | [报告结构](sources/07-nasa/template-tech-report.tex.txt) · [源码包](sources/07-nasa/nasa-latex-docs-master.zip) | ★★★★☆ |
| [08 Eisvogel](https://github.com/Wandmalfarbe/pandoc-latex-template) | Pandoc 与 LaTeX 版式，封面、代码、页眉和图表 | [发布包](sources/08-eisvogel/Eisvogel-3.5.1.zip) · [代码示例](sources/08-eisvogel/code-blocks-listings.pdf) · [图表示例](sources/08-eisvogel/images-and-tables.pdf) | ★★★★☆ |

星级保留自本次调研，表示与本项目场景的匹配程度。arc42 由 Gernot Starke 和 Peter Hruschka 创建，参见[原许可说明](sources/02-arc42/LICENSE.txt)与 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。

## 将来写文档时如何选

| 计划章节 | 优先参考 | 交付前自查 |
| --- | --- | --- |
| 技术概述、总结 | GitLab、Go | 读者能否在第一页看到结论、适用范围和待决事项？ |
| 总体设计 | arc42、Go | 有没有交代模块边界、一个关键运行场景与方案取舍？ |
| 核心算法、软件实现 | Autoware | 数学符号、代码变量、接口字段、单位和坐标系能否一一对应？ |
| 配置与使用 | Nav2 | 哪些参数互相影响，默认行为怎样复现？ |
| 测试、风险与限制 | Kubernetes KEP | 比较基线、验收条件、证据和未验证部分是否明确？ |
| 封面、目录、正文排版 | NASA、Eisvogel | 标题、图表和代码能否在中文内容下正常换行、分页和打印？ |

## 归档约定

原始资料保存在 [sources/](sources/)，每组有对应的 `LICENSE.txt`。单独供阅读的 TeX 文件加了 `.txt` 后缀，避免编辑时误触发工作区编译。原包保留上游文件名和目录。部分单篇 Markdown 里的相对链接、站点指令和注释依赖上游仓库，离线查阅优先使用本索引。

[manifest.json](manifest.json) 记录本地路径、来源、字节数与 SHA-256。来源中的 `!` 分隔压缩包与包内路径。分支链接会随上游变化，归档以本地副本为准。参考资料只供查阅，不加入两个模板的编译流程。
