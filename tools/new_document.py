"""从项目的技术模板生成一份可独立编译的中文文档，不复制示例数据。"""
import argparse
from datetime import date
import json
from pathlib import Path
import re
import shutil
import tempfile

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "技术模板"
STARTERS = TEMPLATE / "starters"
KINDS = {"technical": "技术报告", "report": "日常汇报", "note": "技术笔记"}


def literal(value):
    if any(ord(c) < 32 for c in value):
        raise ValueError("元数据须为单行文本")
    escapes = {c: "\\" + c for c in "#$%&_{}"}
    escapes.update({"\\": r"\textbackslash{}", "^": r"\textasciicircum{}",
                    "~": r"\textasciitilde{}"})
    return "".join(escapes.get(c, c) for c in value.strip())


def write(path, text):
    path.write_text(text, encoding="utf-8")


def populate(dest, values):
    for folder in ("chapters", "figures", "codes", "data", "styles", "frontmatter",
                   "tools", ".vscode"):
        (dest / folder).mkdir()
    for style in (TEMPLATE / "styles").glob("*.sty"):
        shutil.copyfile(style, dest / "styles" / style.name)
    for name in ("frontmatter/cover.tex", "frontmatter/contents.tex", "tools/images.py",
                 "tools/check_release.py", "tools/export_document.py", "速查手册.md"):
        shutil.copyfile(TEMPLATE / name, dest / name)
    for name, hint in {
        "symbols": r"\ReportSymbol{符号}{含义}{单位}{代码变量}",
        "acronyms": r"\ReportAcronym{缩写}{英文全称}{中文释义}",
        "revisions": r"\ReportRevision{版本}{日期}{修订人}{说明}",
    }.items():
        write(dest / "frontmatter" / (name + ".tex"), "% !TEX root = ../main.tex\n% " + hint + "\n")
    write(dest / "references.bib", "")
    write(dest / ".gitignore", ".build/\n__pycache__/\n")
    write(dest / "README.md", (STARTERS / "使用说明.md").read_text(encoding="utf-8"))
    # 只共享入口的加载顺序。新文档不保留示例章、示例附录和相应条件分支。
    prefix, marker, _ = (TEMPLATE / "main.tex").read_text(encoding="utf-8").partition("\\ReportStart\n")
    if not marker:
        raise ValueError("主模板缺少 ReportStart，请检查生成入口")
    write(dest / "main.tex", prefix + marker + r"""
\input{chapters/01-main}
% 新章节从这里继续载入

\ReportPrintReferences
\end{document}
""")
    shutil.copyfile(STARTERS / (values["mode"] + ".tex"), dest / "chapters/01-main.tex")
    meta = (STARTERS / "metadata.tex.in").read_text(encoding="utf-8")
    write(dest / "metadata.tex", re.sub(r"@([a-z]+)@", lambda m: literal(values[m[1]]), meta))
    settings = json.loads((ROOT / ".vscode/settings.json").read_text(encoding="utf-8-sig"))
    latex = {k: v for k, v in settings.items() if k.startswith("latex-workshop.")}
    latex["files.exclude"] = {"**/.build": True}
    write(dest / ".vscode/settings.json", json.dumps(latex, ensure_ascii=False, indent=4) + "\n")
    shutil.copyfile(ROOT / ".vscode/mylatex.code-snippets", dest / ".vscode/mylatex.code-snippets")


def create(name, mode="technical", output=ROOT / "文档", title=None, author="Syagao",
           project="", number=""):
    if (not name.strip() or name != name.strip() or name.endswith(".")
            or re.search(r'[<>:"/\\|?*\x00-\x1f]', name)
            or re.fullmatch(r"(?:CON|NUL|PRN|AUX|COM[1-9]|LPT[1-9])",
                            name.split(".", 1)[0].rstrip(), re.I)):
        raise ValueError("请使用有效的单层目录名，父目录用 --output 指定")
    title = name if title is None else title
    if not title.strip():
        raise ValueError("标题不能为空")
    parent = Path(output).expanduser().resolve()
    dest = parent / name
    if dest.exists() or dest.is_symlink():
        raise FileExistsError(f"目录已存在，未覆盖 {dest}")
    parent.mkdir(parents=True, exist_ok=True)
    today = date.today()
    with tempfile.TemporaryDirectory(dir=parent, prefix=".new-") as temp:
        stage = Path(temp) / "document"
        stage.mkdir()
        populate(stage, dict(mode=mode, kind=KINDS[mode], title=title, author=author,
                             project=project, number=number,
                             date=f"{today.year} 年 {today.month} 月 {today.day} 日"))
        # 新文件继承目标目录的访问权限，避免把 Windows 临时目录的私有 ACL 带出。
        shutil.copytree(stage, dest, copy_function=shutil.copyfile)
    return dest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="文档目录名，同时作为默认题名")
    parser.add_argument("--mode", choices=KINDS, default="technical")
    parser.add_argument("--output", type=Path, default=ROOT / "文档", help="文档父目录")
    parser.add_argument("--title", help="自定义题名")
    parser.add_argument("--author", default="Syagao")
    parser.add_argument("--project", default="")
    parser.add_argument("--number", default="")
    try:
        doc = create(**vars(parser.parse_args()))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(f"文档已创建  {doc}\n正文入口    {doc / 'chapters/01-main.tex'}")
