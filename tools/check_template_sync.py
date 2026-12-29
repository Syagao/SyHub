"""只读检查技术模板的手册副本和交付包，忽略换行风格。"""
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
TECH = ROOT / "技术模板"
GUIDE = TECH / "使用手册"
SNIPPETS = ".vscode/mylatex.code-snippets"
STYLES = ("comparison", "engineering", "statistics", "images", "diagrams",
          "research", "experiments", "labplots", "features", "sciencecharts", "robotics", "interactive")
FILES = (SNIPPETS, "速查手册.md", "tools/export_document.py",
         *(f"styles/{name}.sty" for name in STYLES))


def mismatches():
    def content(path):
        return path.read_text("utf-8-sig")

    def compare(first, second):
        if not first.exists() or not second.exists() or content(first) != content(second):
            yield f"{first.relative_to(ROOT)} 与 {second.relative_to(ROOT)}"

    for file in FILES:
        yield from compare(TECH / file, GUIDE / file)
    yield from compare(ROOT / SNIPPETS, TECH / SNIPPETS)
    for archive in (TECH / "技术模板使用手册-源码.zip",
                    *(TECH / "examples/起始包" / (name + ".zip") for name in ("空白技术文档", "日常汇报", "技术笔记"))):
        if not archive.is_file():
            yield str(archive)
            continue
        with ZipFile(archive) as z:
            for file in FILES:
                if (file not in z.namelist() or
                        z.read(file).decode("utf-8-sig").replace("\r\n", "\n") != content(TECH / file)):
                    yield f"{archive.name} / {file}"


if __name__ == "__main__":
    issues = list(mismatches())
    for item in issues:
        print("缺失或内容不同  " + item)
    if issues:
        raise SystemExit(1)
    print("技术模板的手册副本和四份交付包检查通过。")
