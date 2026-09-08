English | [简体中文](README_zh.md)

# Zero-DevToolbox

> Project-agnostic AI development skills that you can reuse in any repository.

![License](https://img.shields.io/badge/License-MIT-green)

Zero-DevToolbox contains 12 general development workflows—not business rules, directory layouts, or technology assumptions from a specific project. Each skill inspects the active project's code, configuration, tests, and documentation at runtime, so the same workflow can be used across languages, frameworks, and repositories.

- **General:** not tied to a particular project, framework, or domain.
- **Independent:** copy and use the complete collection or a single skill.
- **Safe:** each workflow limits its scope and verifies results against the real project.

## Quick start

### 1. Install

Clone this repository:

```bash
git clone https://github.com/DreamCasterZero/Zero-DevToolbox.git
```

Copy all skills, or only the skill directories you need, into the target project's `.agents/skills/` directory:

```text
your-project/
└─ .agents/
   └─ skills/
      ├─ readme/
      ├─ trace-code-flow/
      └─ ...
```

### 2. Invoke a skill

In your AI coding session, enter `$skill-name` followed by the task, scope, and validation requirement:

```text
$optimize-target-code optimize the parse method in src/parser.ts and run its focused tests.
```

Naming the skill explicitly ensures that the matching workflow is used.

## Skill usage

| Skill | Use it when | Example |
|---|---|---|
| `$add-code-comments` | Add a few necessary `//` comments without changing behavior | `$add-code-comments add Chinese comments to the coordinate transforms in src/geometry.cs.` |
| `$commit` | Review Git changes, prepare a commit message, commit, and push | `$commit review the changes, then commit and push everything except docs/draft.md.` |
| `$generate-codex-handoff` | Turn the current progress into a prompt for a new Codex conversation | `$generate-codex-handoff summarize this task and create a handoff prompt.` |
| `$generate-latex-document` | Convert notes or codebase analysis into an Overleaf-ready `.tex` document | `$generate-latex-document turn notes.md into a technical document.` |
| `$init-project-knowledge` | Create an `AGENTS.md`-guided project knowledge base for the first time | `$init-project-knowledge analyze this project and initialize its knowledge base.` |
| `$optimize-target-code` | Improve a specific function, class, or file while preserving behavior | `$optimize-target-code optimize src/parser.ts and run the focused tests.` |
| `$readme` | Create, review, or update a README from the project's real contents | `$readme inspect this project and update its English and Chinese READMEs.` |
| `$reduce-code-redundancy` | Audit or remove duplicate implementations, unused code, and redundant files | `$reduce-code-redundancy mode=audit inspect src/services.` |
| `$refactor-code` | Improve structure, naming, and responsibilities without adding features | `$refactor-code refactor src/order/service.ts without changing external behavior.` |
| `$research-open-source` | Research mature open-source implementations, licenses, and adaptation costs before coding | `$research-open-source research incremental parsing in TypeScript; do not modify code yet.` |
| `$trace-code-flow` | Trace a feature's call chain, data flow, state, and units without modifying files | `$trace-code-flow trace a login request from the route to token generation.` |
| `$update-project-knowledge` | Record confirmed, durable information in an existing knowledge base after a task | `$update-project-knowledge review this task and update the project knowledge base if needed.` |

Each skill's `SKILL.md` defines its scope and workflow.

## Other reusable configuration

- `.cursor/rules/`: reusable Cursor coding guidance.
- `ignore/`: `.gitignore`, `.claudeignore`, and `.cursorignore` templates; review them before copying.
- `.editorconfig`: shared encoding, line-ending, and indentation defaults.

This repository is a collection of skills and configuration, not an executable application, so it has no dependency installation, build, or test command.

## License

[MIT License](LICENSE) © 2026 DreamCasterZero
