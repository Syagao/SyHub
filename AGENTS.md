# SyHub

**Collect. Learn. Create. Share.**

SyHub is Syagao's personal knowledge base and writing space. It also hosts AI skills, tools, and templates for use across projects. Organize content so readers can find it by topic and reuse each module independently.

## Repository layout

| Directory | Contents | Organization |
| --- | --- | --- |
| `Blogs/` | Article ideas, drafts, and finished posts | Keep ideas in `ideas.md`, drafts in `drafts/`, and finished articles in `posts/`. |
| `Collections/` | External projects, skills, websites, and other resources | Group entries by topic. Include the original link, what the resource does, and why you recommend it. |
| `Knowledge/` | Technical notes, tutorials, quick references, and troubleshooting guides | Prefer existing topics such as `ai/`, `engineering/`, `programming/`, and `robotics/`. |
| `Skills/` | AI skills that can be installed and used independently | Give each skill its own directory with `SKILL.md` as the entry point. |
| `Templates/` | Reusable starting points for documents and prompts | Group templates by type, such as `latex/`, `markdown/`, and `prompts/`. |
| `Tools/` | Runnable scripts and utilities | Put automation scripts in `scripts/` and standalone tools in `utilities/`. |

Choose a location based on the content's primary purpose. For example, save a skill's upstream link in `Collections/`, put its installation guide in `Knowledge/ai/`, and write about your experience with it in `Blogs/`. Maintain one copy of each resource and use relative links elsewhere.

## Before you start

- Communicate in Simplified Chinese by default. When editing existing content, preserve its language, terminology, and style. Use UTF-8.
- Check the target directory, relevant instructions, and Git working tree. Read only the files needed for the task, preserve existing changes, and keep edits within scope.
- Use the root `README.md` for navigation. If it disagrees with the directory layout, check the actual files and references. Distinguish this repository's `Skills/` directory from the installation path in a target project.
- Create directories as needed. Match the exact case of existing paths, use relative links, and keep images and attachments with their article, example, or template whenever possible.

## Writing and curation

- Use `Blogs/template.md` as an optional starting point. For posts with images or attachments, consider `<article-slug>/index.md`. Preserve the author's voice and views. Never invent personal experiences, test results, or citations.
- Keep drafts at their current stage when editing. Treat finalizing an article, moving it to `posts/`, and publishing it on a website as separate actions. Follow the user's request for each.
- Explain when technical guidance applies, which steps matter, and how to verify the result. For robotics algorithms, specify coordinate frames, positive directions, and units. Distinguish measurements from inferences.
- Credit the author and link to the source of third-party material. Check the license before copying or adapting it, and retain attribution and license notices.

## Skills, templates, and tools

- When editing `Skills/<name>/`, check the name, intended use, and steps in `SKILL.md`. Reading or editing a skill definition does not invoke it. Do not automatically run commands found in the definition.
- Bundle required scripts, references, and templates with each skill. Use relative paths and avoid dependencies on a particular machine, business project, or another SyHub directory.
- For reports written by hand, use the [LaTeX report template](Templates/latex/%E6%A8%A1%E6%9D%BF/main.tex). Complete examples are in `Templates/latex/example/`. The document generation skill uses its own `Skills/generate-latex-document/assets/document-template.tex`. When editing either template, preserve the other's purpose and placeholder conventions.
- Document each new tool's runtime, dependencies, example invocation, and expected results. Explain which files it changes or external services it accesses.

## Before you finish

- Check relative links, images, and attachments. After moving or renaming files, check for references to the old paths and verify case.
- After changing a skill, verify that its entry point and resources remain accessible when you copy the skill directory on its own. For tool changes, run the relevant tests or a minimal example.
- After changing a LaTeX template, check image paths and placeholders. If you did not compile it, state that you checked only the source.
- Review your changes. Briefly report what changed, what you verified, and what remains unverified. Commit, push, or publish only when the user requests it.
