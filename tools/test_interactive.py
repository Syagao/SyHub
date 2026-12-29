"""从两种空白稿试编交互、静态和打印模式。需要 XeLaTeX、ocgx2 及其依赖。"""
from pathlib import Path
import json
import re
import shutil
import subprocess
import sys
import tempfile
import zlib

ROOT = Path(__file__).resolve().parents[1]


def compile_doc(doc):
    subprocess.run([sys.executable, "-B", "-X", "utf8", "tools/check_release.py",
                    "--draft", "--pdf"], cwd=doc, check=True)
    # XeLaTeX 的 xdvipdfmx 将动作和图层字典放在压缩对象流中。
    raw = (doc / "main.pdf").read_bytes()
    streams = [raw]
    for marker in re.finditer(rb"\bstream\r?\n", raw):
        try:
            streams.append(zlib.decompress(raw[marker.end():]))
        except zlib.error:
            pass
    return b"\n".join(streams)


def defaults(snippet):
    slots = {}

    def replace(m):
        key, value, ref = m.groups()
        if ref:
            return slots[ref]
        slots[key] = value
        return value

    return re.sub(r"\$\{(\d+):([^}]+)\}|\$(\d+)", replace, "\n".join(snippet["body"]))


def check(root, generator, temp):
    doc = temp / root.name
    subprocess.run([sys.executable, "-B", "-X", "utf8", str(generator),
                    root.name, "--output", str(temp)], check=True)
    figures = root / "examples/交互式文档/figures"
    for image in ("before.pdf", "after.pdf"):
        shutil.copyfile(figures / image, doc / "figures" / image)
    snippets = json.loads((doc / ".vscode/mylatex.code-snippets").read_text("utf-8"))
    samples = {s["prefix"]: defaults(s) for s in snippets.values()
               if s["prefix"] in ("mlswitch", "mllayer", "mlproof")}
    first = next((doc / "chapters").glob("01-*.tex"))
    first.write_text(r"\chapter{图层切换}" + "\n" + "\n".join([
        samples["mlswitch"], samples["mllayer"], samples["mlproof"],
        r"\ReportBeforeAfter{before}{after}{对比}{fig:diff}",
        r"\begin{ReportLayer}[0]{note}{说明}补充说明\end{ReportLayer}",
        r"\ReportToggle{note}{显示说明}"]), encoding="utf-8")
    metadata = doc / "metadata.tex"
    base = metadata.read_text("utf-8")
    for mode in ("interactive", "standard", "print"):
        metadata.write_text(base.replace(r"\ReportInteraction}{standard}",
                                         r"\ReportInteraction}{" + mode + "}"), encoding="utf-8")
        data = compile_doc(doc)
        assert (b"/OCProperties" in data) == (mode == "interactive")
        assert data.count(b"/SetOCGState") == (6 if mode == "interactive" else 0)
        print(root.name, mode, "OK", flush=True)


if __name__ == "__main__":
    build = ROOT / "技术模板/.build"
    build.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=build) as work:
        check(ROOT / "技术模板", ROOT / "tools/new_document.py", Path(work).resolve())
        check(ROOT / "工程模板", ROOT / "工程模板/tools/new_case.py", Path(work).resolve())
