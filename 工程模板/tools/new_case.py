"""从工程模板创建可独立编译的空白案例。仅使用本目录的模板和 Python 标准库。"""
import argparse
from datetime import date
from pathlib import Path
import re
import shutil
import tempfile

ROOT = Path(__file__).resolve().parents[1]
TYPES = ("evolution", "debug", "optimization", "practice")
SKILL = ".agents/skills/write-mylatex-case"


def literal(value):
    if any(ord(c) < 32 for c in value):
        raise ValueError("元数据须为单行文本")
    escapes = {c: "\\" + c for c in "#$%&_{}"}
    escapes.update({"\\": r"\textbackslash{}", "^": r"\textasciicircum{}",
                    "~": r"\textasciitilde{}"})
    return "".join(escapes.get(c, c) for c in value.strip())


def populate(dest, fields):
    files = ["frontmatter/cover.tex", "frontmatter/contents.tex",
             "tools/images.py", "tools/check_release.py", "tools/export_document.py",
             ".vscode/settings.json", ".vscode/mylatex.code-snippets",
             SKILL + "/SKILL.md", SKILL + "/agents/openai.yaml", "styles/packages.tex"]
    files.extend(p.relative_to(ROOT) for p in (ROOT / "styles").glob("*.sty"))
    for name in files:
        target = dest / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, target)
    for folder in ("chapters", "figures", "codes", "data"):
        (dest / folder).mkdir()

    def write(name, text):
        (dest / name).write_text(text, encoding="utf-8")

    shutil.copyfile(ROOT / "starters/main.tex.in", dest / "main.tex")
    for name in ("symbols", "acronyms", "revisions"):
        write("frontmatter/" + name + ".tex", "% !TEX root = ../main.tex\n")
    write("references.bib", "")
    write(".gitignore", ".build/\n__pycache__/\n")
    for name in ("01-background", "02-evolution"):
        shutil.copyfile(ROOT / "starters" / (name + ".tex"), dest / "chapters" / (name + ".tex"))
    meta = (ROOT / "starters/metadata.tex.in").read_text(encoding="utf-8")
    write("metadata.tex", re.sub(r"@([a-z]+)@", lambda m: literal(fields[m[1]]), meta))
    # 去掉母版专有的创建入口和示例链接，保留写法与命令说明。
    guide = (ROOT / "速查手册.md").read_text(encoding="utf-8")
    guide = re.sub(r"<!-- template-only -->.*?<!-- /template-only -->", "", guide, flags=re.S)
    write("速查手册.md", guide)
    write("README.md", "# 工程案例\n\n在 metadata.tex 设置类型与标题，编辑 chapters 下的两章。"
          "用 VS Code 打开本目录并编译 main.tex，或运行 `python tools/check_release.py --draft --pdf`。"
          "写法见 [速查手册](速查手册.md)。\n")


def create(name, case_type="evolution", output=ROOT.parent / "文档", title=None,
           author="Syagao", project="", number=""):
    if (not name.strip() or name != name.strip() or name.endswith(".")
            or re.search(r'[<>:"/\\|?*\x00-\x1f]', name)
            or re.fullmatch(r"(?:CON|NUL|PRN|AUX|COM[1-9]|LPT[1-9])",
                            name.split(".", 1)[0].rstrip(), re.I)):
        raise ValueError("请使用有效的单层目录名，父目录用 --output 指定")
    if case_type not in TYPES:
        raise ValueError("未知案例类型")
    title = name if title is None else title
    if not title.strip():
        raise ValueError("标题不能为空")
    parent = Path(output).expanduser().resolve()
    dest = parent / name
    if dest.exists() or dest.is_symlink():
        raise FileExistsError(f"已存在，未覆盖 {dest}")
    parent.mkdir(parents=True, exist_ok=True)
    today = date.today()
    with tempfile.TemporaryDirectory(dir=parent, prefix=".new-case-") as tmp:
        stage = Path(tmp) / "case"
        populate(stage, dict(kind=case_type, title=title, project=project, author=author,
                             number=number, date=f"{today.year} 年 {today.month} 月 {today.day} 日"))
        shutil.copytree(stage, dest, copy_function=shutil.copyfile)
    return dest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="文档目录名，同时作为默认题名")
    parser.add_argument("--type", dest="case_type", choices=TYPES, default="evolution")
    parser.add_argument("--output", type=Path, default=ROOT.parent / "文档", help="文档父目录")
    parser.add_argument("--title")
    parser.add_argument("--author", default="Syagao")
    parser.add_argument("--project", default="")
    parser.add_argument("--number", default="")
    try:
        doc = create(**vars(parser.parse_args()))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"已创建  {doc}\n入口    {doc / 'main.tex'}")
