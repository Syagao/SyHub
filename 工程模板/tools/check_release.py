"""在独立目录编译，检查引用、文件、版面和样例残留。默认按正式发布要求检查。"""
import argparse
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]

MESSAGES = {
    "doctitle": "缺少文档题名",
    "docauthor": "缺少文档作者",
    "docversion": "缺少文档版本",
    "docdate": "缺少更新日期",
    "status": "文档状态尚未设为“正式发布”",
    "draft-watermark": "仍启用了草稿水印",
    "internal-label": "内部资料水印与文档密级不一致",
    "draft-image": "仍启用了图片草稿模式",
    "git-id": "Git 提交号应为 7 至 64 位十六进制字符",
    "empty-sync": "已启用版本同步，修订记录为空",
    "version-mismatch": "文档版本与末条修订记录不一致",
    "date-mismatch": "更新日期与末条修订记录不一致",
    "revision-author": "修订记录缺少修订人",
    "revision-description": "修订记录缺少修订说明",
}
RERUN = re.compile(r"Rerun to get|rerunfilecheck Warning|Please rerun LaTeX|"
                   r"Label\(s\) may have changed|Rerun LaTeX")
PROBLEMS = re.compile(r"Missing character:|Overfull \\[hv]box|"
                      r"(?:LaTeX|Package \S+) Warning:.*(?:undefined|Missing image|"
                      r"SVG cache|SVG disabled|multiply defined|multiply-defined|"
                      r"Please \(re\)run Biber|Citation .*not found)", re.I)


PLACEHOLDERS = re.compile(
    r"同一条指令，为什么两只夹臂没能一起打开|本文用假设场景演示排查过程|"
    r"让两只夹臂打开，程序里只写了两行|"
    r"工程案例标题|示例稿|张三|待填写|待替换|请在此填写|"
    r"\b(?:TODO|FIXME|XXXX+|CODEX[A-Z]+)\b|\{\{[A-Z][A-Z0-9_]{2,39}\}\}")


def scan_sources(root, recorder):
    """只检查本轮实际载入的项目 TeX 文件，忽略注释、未启用的章节和宏包。"""
    seen = set()
    for row in recorder.read_text(encoding="utf-8", errors="replace").splitlines():
        if not row.startswith("INPUT ") or not row.lower().endswith(".tex"):
            continue
        path = (root / row[6:]).resolve()
        if path in seen or not path.is_relative_to(root) or not path.is_file():
            continue
        seen.add(path)
        rel = path.relative_to(root)
        if ".build" in rel.parts:
            continue
        has_body = False
        for n, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
            text = re.split(r"(?<!\\)%", line, maxsplit=1)[0].strip()
            match = PLACEHOLDERS.search(text)
            if match:
                yield f"{rel}:{n}  请核对示例或占位内容 {match[0]}"
            if re.fullmatch(r"\\CaseQuestion(?:\[[^]]*\])?\{[^{}]*\}\{[^{}]*\}(?:\[[^]]*\])?", text):
                continue
            if re.sub(r"\\(?:chapter|section|label)\*?\{[^{}]*\}", "", text).strip():
                has_body = True
        if rel.parent == Path("chapters") and not has_body:
            yield f"{rel}  章节尚未填写正文"


def run(args, root):
    process = subprocess.run(args, cwd=root, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, encoding="utf-8", errors="replace")
    if process.returncode:
        raise RuntimeError(args[0] + " 编译失败\n" + "\n".join(process.stdout.splitlines()[-22:]))


def check(folder, source="main.tex", *, root=ROOT, draft=False, save_pdf=False):
    # 让 TeX 读取实际配置和修订记录。独立 job 避免沿用上一次编译的引用。
    tex = ["xelatex", "-halt-on-error", "-interaction=nonstopmode", "-file-line-error",
           "-recorder", "-jobname=main", "-output-directory=" + folder.as_posix(),
           source if draft else r"\def\ReportReleaseCheck{1}\input{" + source + "}"]
    base = root / folder / "main"
    for attempt in range(4):
        run(tex, root)
        log = base.with_suffix(".log").read_text(encoding="utf-8", errors="replace")
        if attempt == 0 and base.with_suffix(".bcf").exists():
            run(["biber", "--output-directory=" + folder.as_posix(), "main"], root)
        if attempt >= 1 and not RERUN.search(log):
            break
    errors = set()
    if (not draft and "REPORT-CHECK: active" not in log) or not base.with_suffix(".pdf").is_file():
        errors.add("未能确认文档管理模块和 PDF 输出，请检查主文件")
    for key in re.findall(r"^REPORT-FAIL:\s*([\w-]+)", log, re.M):
        errors.add(MESSAGES.get(key, key))
    if RERUN.search(log):
        errors.add("四遍编译后目录或引用仍未稳定")
    errors.update(line.strip() for line in log.splitlines() if PROBLEMS.search(line))
    for issue in scan_sources(root, base.with_suffix(".fls")):
        if draft:
            print("提示  " + issue)
        else:
            errors.add(issue)
    for message in sorted(errors):
        print("未通过  " + message)
    if errors:
        return 1
    if save_pdf:
        base.with_suffix(".pdf").replace(root / "main.pdf")
    print(("草稿" if draft else "发布") + "检查通过。请人工复核内容、图表和分页。")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", action="store_true", help="允许草稿状态和占位内容，仍检查编译和链接")
    parser.add_argument("--pdf", action="store_true", help="检查通过后更新同级 main.pdf")
    args = parser.parse_args()
    build = ROOT / ".build"
    build.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="check-", dir=build) as tmp:
        return check(Path(tmp).relative_to(ROOT), draft=args.draft, save_pdf=args.pdf)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, RuntimeError) as exc:
        print(exc, file=sys.stderr)
        sys.exit(2)
