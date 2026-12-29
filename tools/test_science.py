"""在两种独立新文档中验证频响计算及模拟耗时的区间。运行 python -B tools/test_science.py。"""
import csv
import math
from pathlib import Path
import re
import statistics
import subprocess
import sys
import tempfile

from new_document import ROOT, create as report

sys.path.insert(0, str(ROOT / "工程模板/tools"))
from new_case import create as case


PROBE = r"""
\ExplSyntaxOn
\iow_new:N \g_sciprobe_stream
\iow_open:Nn \g_sciprobe_stream {probe.txt}
\cs_new_protected:Npn \sciprobe_dump:
  {
    \iow_now:Ne \g_sciprobe_stream {\l__sci_mag_tl}
    \iow_now:Ne \g_sciprobe_stream {\l__sci_phase_tl}
    \iow_now:Ne \g_sciprobe_stream {\l__sci_pos_tl}
    \iow_now:Ne \g_sciprobe_stream {\l__sci_neg_tl}
  }
\ReportResponse[2]{0.1}{10}{1/(1+\ReportOmega^2)}{-\ReportOmega/(1+\ReportOmega^2)}
\sciprobe_dump:
\ReportLowPass[2]{1}{10}{0.4}{1}{100}
\sciprobe_dump:
\iow_close:N \g_sciprobe_stream
\ExplSyntaxOff
\begin{ReportDiagram}{响应}{fig:probe}
  \ReportBode
\end{ReportDiagram}
"""


def verify_response(doc, chapter):
    meta = doc / "metadata.tex"
    meta.write_text(meta.read_text("utf8").replace("science=false", "science=true"), "utf8")
    (doc / "chapters" / chapter).write_text("\\chapter{频响}\n" + PROBE, "utf8")
    build = doc / ".build"
    build.mkdir(exist_ok=True)
    for _ in range(2):
        run = subprocess.run(["xelatex", "--disable-installer", "-output-directory=.build",
                              "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                             cwd=doc, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if run.returncode:
            raise RuntimeError(run.stdout[-1400:].decode("utf8", errors="replace"))
    lines = (build / "probe.txt").read_text("ascii").splitlines()
    assert len(lines) == 8
    for start, freqs, system in [
        (0, [.1, 1, 10], lambda s: 1 / (1 + s)),
        (4, [1, 10, 100], lambda s: 100 / (s*s + 8*s + 100)),
    ]:
        points = [system(1j * w) for w in freqs]
        expected = [
            [(w, 20 * math.log10(abs(z))) for w, z in zip(freqs, points)],
            [(w, math.degrees(math.atan2(z.imag, z.real))) for w, z in zip(freqs, points)],
            [(z.real, z.imag) for z in points],
            [(z.real, -z.imag) for z in reversed(points)],
        ]
        for line, pairs in zip(lines[start:start+4], expected):
            actual = re.findall(r"\(([^,]+),([^)]+)\)", line)
            assert len(actual) == len(pairs), line
            for pair, ref in zip(actual, pairs):
                for value, target in zip(pair, ref):
                    assert math.isclose(float(value), target, abs_tol=1e-9), (value, target)


def verify_intervals(data):
    def read(name):
        with (data / name).open(encoding="utf8", newline="") as stream:
            return list(csv.DictReader(stream))

    samples = read("latency.csv")
    intervals = read("latency-ci.csv")
    assert len(samples) == 10 and len(intervals) == 2
    for group, row, count in zip(("A", "B"), intervals, (7, 10)):
        values = [float(r[group]) for r in samples]
        assert sum(v <= 11 for v in values) == count
        mean = statistics.mean(values)
        half = 2.262157 * statistics.stdev(values) / math.sqrt(len(values))
        for col, value in zip(("mean", "half", "lo", "hi"), (mean, half, mean-half, mean+half)):
            assert abs(float(row[col]) - value) < .0000051


if __name__ == "__main__":
    for template, create, chapter in [("技术模板", report, "01-overview.tex"),
                                      ("工程模板", case, "01-background.tex")]:
        root = ROOT / template
        verify_intervals(root / "examples/高级科研绘图/data")
        (root / ".build").mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=root / ".build") as tmp:
            verify_response(create("独立测试", output=Path(tmp)), chapter)
        print(template, "频响与区间通过")
