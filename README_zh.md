[English](README.md) | 简体中文

# Zero-DevToolbox

> 一套与具体项目无关、可直接复用的 AI 开发 Skill。

![License](https://img.shields.io/badge/License-MIT-green)

这里包含 12 个通用开发工作流，不包含任何项目专属的业务规则、目录结构或技术栈假设。每个 Skill 都会在运行时读取当前项目的代码、配置、测试和文档，因此可以用于不同语言、框架和仓库。

- **通用：** 不绑定某个项目、框架或业务。
- **独立：** 每个 Skill 都可以单独复制和使用。
- **安全：** 默认限制修改范围，并要求基于真实项目内容进行验证。

## 快速开始

### 1. 安装

克隆仓库：

```bash
git clone https://github.com/DreamCasterZero/Zero-DevToolbox.git
```

将全部 Skill，或你需要的单个 Skill 目录，复制到目标项目的 `.agents/skills/`：

```text
你的项目/
└─ .agents/
   └─ skills/
      ├─ readme/
      ├─ trace-code-flow/
      └─ ...
```

### 2. 调用

在 AI 编码会话中输入 `$skill-name`，再说明任务、范围和验证要求：

```text
$optimize-target-code 优化 src/parser.ts 中的 parse 方法，并运行相关测试。
```

明确写出 Skill 名称可以确保使用对应工作流。

## Skill 用法

| Skill | 什么时候用 | 调用示例 |
|---|---|---|
| `$add-code-comments` | 为指定代码补充少量必要的 `//` 注释，不改变行为 | `$add-code-comments 为 src/geometry.cs 中的坐标转换逻辑补充中文注释。` |
| `$commit` | 检查当前 Git 改动，生成提交信息并提交、推送 | `$commit 检查当前改动，提交并推送；不要包含 docs/draft.md。` |
| `$generate-codex-handoff` | 把当前进度整理成可粘贴到新 Codex 对话的交接提示词 | `$generate-codex-handoff 总结当前任务，并生成新对话交接提示词。` |
| `$generate-latex-document` | 将笔记或代码库分析整理成可上传 Overleaf 的 `.tex` 文档 | `$generate-latex-document 将 notes.md 整理成技术文档。` |
| `$init-project-knowledge` | 首次为项目建立 `AGENTS.md` 和结构化知识库 | `$init-project-knowledge 分析当前项目并初始化项目知识库。` |
| `$optimize-target-code` | 优化指定函数、类或文件，同时保持原有行为 | `$optimize-target-code 优化 src/parser.ts，并运行相关测试。` |
| `$readme` | 根据项目真实内容创建、检查或更新 README | `$readme 检查当前项目并更新中英文 README。` |
| `$reduce-code-redundancy` | 审计或清理重复实现、无用代码和冗余文件 | `$reduce-code-redundancy mode=audit 检查 src/services。` |
| `$refactor-code` | 在不新增功能的前提下整理结构、命名和职责 | `$refactor-code 重构 src/order/service.ts，保持外部行为不变。` |
| `$research-open-source` | 编码前调研成熟开源实现、许可证和适配成本 | `$research-open-source 调研 TypeScript 的增量解析实现，先不要修改代码。` |
| `$trace-code-flow` | 只读追踪功能的调用链、数据流、状态和单位 | `$trace-code-flow 追踪登录请求从路由入口到令牌生成的流程。` |
| `$update-project-knowledge` | 在任务结束后，把已确认的长期信息同步到现有知识库 | `$update-project-knowledge 检查本次改动并按需更新项目知识库。` |

每个目录中的 `SKILL.md` 定义了该 Skill 的适用范围和执行规则。

## 其他通用配置

- `.cursor/rules/`：可复用的 Cursor 编码规则。
- `ignore/`：`.gitignore`、`.claudeignore` 和 `.cursorignore` 模板，复制前请按项目需要检查规则。
- `.editorconfig`：通用的编码、换行和缩进设置。

本仓库是 Skill 与配置集合，不是可执行应用，因此没有依赖安装、构建或测试命令。

## License

[MIT License](LICENSE) © 2026 DreamCasterZero
