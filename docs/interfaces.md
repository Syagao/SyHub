# 编译与接口

[返回索引](INDEX.md)

## 技术模板封面

在 [metadata.tex](../技术模板/metadata.tex) 填写内容。完整示例见[封面填写与换行](../技术模板/README.md#封面填写与换行)。

- `\doctitle` 为完整题名，`\docshorttitle` 为页眉短标题。`\doccovertitle` 留空时按实际宽度依次尝试 27.5、25、23 bp，再按行宽平衡分行。需要保留术语完整时，在 `\doccovertitle` 中填写带 `\\` 的题名，只影响封面。改题名后同步修改或清空该字段。
- 副标题和各信息行留空时自动隐藏。七行按文档编号、文档类型、所属项目、作者、文档版本、文档状态、更新日期排列。全部留空时两条横线也会隐藏。多人署名用顿号分隔，长项目名及作者名单的续行与内容列左对齐。
- `\docdate` 为手动维护的固定日期。封面显示报告版本 `\docversion`。模板版本由 [layout.sty](../技术模板/styles/layout.sty) 的 `\ReportTemplateVersion` 写入 PDF 创建程序属性，发布模板新版本时同步[变更记录](../技术模板/CHANGELOG.md)。

## 技术模板目录与导航

修改 [metadata.tex](../技术模板/metadata.tex) 末尾的 `\ReportNavigation`。保留主文件里的 `\input{frontmatter/contents}`，它还负责恢复正文页边距和页码。版式约定见[目录定稿](decisions.md#技术模板目录定稿)。

| 选项 | 默认值 | 使用说明 |
| --- | --- | --- |
| `toc` | `true` | 生成主目录。关闭后仍可使用 PDF 书签和其他列表 |
| `toc-depth` | `2` | 纸面目录可选 0～2，分别到章、节、小节 |
| `bookmarks-depth` | `3` | 书签可选 0～3，第 3 级可定位到 3.2.1.1 |
| `bookmarks-open-level` | `0` | 可选 0～3，默认仅显示顶层。设为 1 时展开第一层分组和章节，实际显示受阅读器偏好影响 |
| `header-links` | `true` | 正文页眉左侧题名返回目录，右侧返回页眉所示章节的开头。同页多章时取本页首个章标记。关闭主目录时左侧自动取消跳转 |
| `list-figures`、`list-tables`、`list-listings` | 各为 `false` | 分别按图、表、代码题注生成可点击目录。代码使用 `listings`，索引文件分别为 `.lof`、`.lot`、`.lol` |
| `list-symbols`、`list-acronyms` | 各为 `false` | 分别读取[符号定义](../技术模板/frontmatter/symbols.tex)和[缩略语定义](../技术模板/frontmatter/acronyms.tex)。手动维护条目，空表省略，跨页重复表头 |

前置页按主目录、插图目录、表格目录、代码清单目录、数学符号表、缩略语表的顺序排版。各项独立开关，编译稳定后略去空列表。符号可对应单位和代码变量，缩略语示例需按实际报告替换。详见[填写示例](../技术模板/README.md#自动目录)。

**附录按需加入**。在 [main.tex](../技术模板/main.tex) 末尾启用一次 `\appendix`，随后每个附录用一个 `\input` 载入一个章文件。各附录另起一页，页码接续正文，章号为 A、B，节号为 A.1、A.2。图、表、公式、代码各自从 A-1 开始编号。详见[附录示例](../技术模板/README.md#附录)。

## VS Code 工作区

打开包含 [工作区设置](../.vscode/settings.json) 的项目根目录，在目标模板的 `main.tex` 中操作。修改后按 `Ctrl+S` 自动编译，按 `Ctrl+Alt+B` 手动编译，按 `Ctrl+Alt+V` 打开插件预览。

| 适用输入 | 编译次序，成功后均复制 PDF |
| --- | --- |
| 当前两个中文示例 | XeLaTeX 两遍，默认方案 |
| 使用传统 BibTeX 的文档 | XeLaTeX → BibTeX → XeLaTeX 两遍 |
| 使用 Biber 的文档 | XeLaTeX → Biber → XeLaTeX 两遍 |
| 明确支持 pdfLaTeX 的文档 | pdfLaTeX 两遍 |

需切换方案时，在命令面板查找 `LaTeX Workshop: Build with recipe`。当前示例没有文献数据库。接入文献时，BibTeX 读取 `.build/<主文件名>.aux`，Biber 通过 `--output-directory=.build` 查找控制文件并写入结果。两者均从模板目录运行。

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
