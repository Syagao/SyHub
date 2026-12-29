"""将可独立编译的源码与重新生成的 PDF 打包。默认导出草稿，--release 启用发布检查。"""
import argparse
from pathlib import Path
import shutil
import sys
import tempfile
import zipfile

sys.dont_write_bytecode = True
from check_release import ROOT, check

PROJECT_FILES = ("main.tex", "metadata.tex", "references.bib", "速查手册.md",
                 "tools/check_release.py", "tools/images.py", "tools/export_document.py",
                 ".vscode/mylatex.code-snippets", ".gitignore")
FOLDERS = {
    "styles": {".sty", ".cls", ".tex", ".def"},
    "frontmatter": {".tex"},
    "chapters": {".tex"},
    "figures": {".tex", ".tikz", ".pdf", ".png", ".jpg", ".jpeg", ".svg"},
    "codes": {".diff", ".patch", ".py", ".c", ".h", ".cpp", ".hpp", ".rs", ".m", ".java", ".js", ".ts",
              ".cs", ".go", ".sh", ".lua", ".sql", ".txt", ".yaml", ".yml", ".json",
              ".ini", ".toml", ".cfg", ".conf", ".xml"},
    "data": {".csv", ".tsv", ".dat", ".txt", ".json"},
}


def sources(root):
    for name in PROJECT_FILES:
        if (root / name).is_file():
            yield Path(name)
    for folder, extensions in FOLDERS.items():
        for path in sorted((root / folder).rglob("*")):
            rel = path.relative_to(root)
            if any(s.startswith(".") or s == "__pycache__" for s in rel.parts):
                continue
            if path.is_file() and path.suffix.lower() in extensions:
                yield rel
                if path.suffix.lower() == ".svg":
                    cache = Path(".build/svg") / (rel.as_posix() + ".pdf")
                    if (root / cache).is_file():
                        yield cache


def stage_document(dest):
    for folder in FOLDERS:
        (dest / folder).mkdir()
    for rel in sources(ROOT):
        src = ROOT / rel
        if src.is_symlink() or src.resolve() != src:
            raise ValueError(f"请先把链接替换成文档内的普通文件  {rel}")
        target = dest / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, target)
    (dest / "README.md").write_text(
        "# 独立文档\n\n在此目录打开 main.tex，首次用 XeLaTeX 编译三遍以稳定目录页码。"
        "也可运行 `python tools/check_release.py --draft --pdf` 自动选择 Biber 并生成 PDF。"
        "如需更新 SVG，请先用 `python tools/images.py svg` 重新转换。"
        "常用命令见 [速查手册](速查手册.md)。\n", encoding="utf-8")


def export(output, release):
    if output.exists() or output.is_symlink():
        raise FileExistsError(f"目标已存在，请换一个文件名  {output}")
    if output.suffix.lower() != ".zip":
        raise ValueError("输出文件应使用 .zip 扩展名")
    # 在原项目之外重编译，避免依赖旧的辅助文件、父目录或同名成稿。
    with tempfile.TemporaryDirectory(prefix="mylatex-") as tmp:
        dest = Path(tmp).resolve()
        stage_document(dest)
        manifest = sorted(dest.rglob("*"))
        with tempfile.TemporaryDirectory(dir=dest, prefix=".check-") as work:
            if check(Path(work).relative_to(dest), root=dest, draft=not release, save_pdf=True):
                return 1
        output.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(output, "x", compression=zipfile.ZIP_DEFLATED) as archive:
            for file in [*manifest, dest / "main.pdf"]:
                archive.write(file, file.relative_to(dest).as_posix())
    print(f"已导出  {output}")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / (ROOT.name + ".zip"))
    parser.add_argument("--release", action="store_true", help="必须通过正式发布检查")
    args = parser.parse_args()
    try:
        sys.exit(export(args.output, args.release))
    except (OSError, RuntimeError, ValueError) as exc:
        print(exc, file=sys.stderr)
        sys.exit(2)
