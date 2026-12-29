"""在独立的技术报告中编译研发片段，并用 Python 校对 XeLaTeX 的统计结果。"""
import json
import math
from pathlib import Path
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import unittest

from new_document import create, TEMPLATE


def expand(item):
    values = {}

    def fill(match):
        values[match[1]] = match[2] or match[3].split(",")[0]
        return values[match[1]]

    body = re.sub(r"\$\{(\d+)(?::([^}]*)|\|([^}]*)\|)\}", fill, "\n".join(item["body"]))
    return re.sub(r"\$(\d+)", lambda m: values[m[1]], body.replace("\\\\", "\\"))


class Research(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.doc = create("研发统计", output=temp.name)

    def compile(self, body):
        (self.doc / "chapters/01-overview.tex").write_text(
            "\\chapter{验证}\n" + body, encoding="utf-8")
        result = subprocess.run([sys.executable, "-X", "utf8", "tools/check_release.py",
                                 "--draft", "--pdf"], cwd=self.doc, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, encoding="utf8", errors="replace")
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_metrics(self):
        ref = [1, 4, 6, 0, -1, 2]
        samples = [3, 2, 7, -2, 3, 6]
        errors = [a - b for a, b in zip(samples, ref)]
        (self.doc / "data/m.csv").write_text(
            "t,ref,measured\n" + "".join(f"{i},{y},{x}\n" for i, (y, x)
                                          in enumerate(zip(ref, samples))), encoding="utf8")
        expected = dict(n=len(samples), min=min(samples), max=max(samples),
                        mean=statistics.mean(samples), sd=statistics.stdev(samples),
                        var=statistics.variance(samples), median=statistics.median(samples),
                        rms=math.sqrt(statistics.mean(x*x for x in samples)),
                        mae=statistics.mean(map(abs, errors)),
                        rmse=math.sqrt(statistics.mean(x*x for x in errors)),
                        se=statistics.stdev(samples)/math.sqrt(len(samples)),
                        p90=7, p95=7, p99=7)
        body = r"\ReportStudy[ref]{data/m.csv}{measured}{A}" + "\n"
        for k in expected:
            body += rf"\par {k}=\ReportValue[6]{{A}}{{{k}}}" + "\n"
        self.compile(body)
        text = subprocess.check_output(["pdftotext", "-enc", "UTF-8", "main.pdf", "-"],
                                       cwd=self.doc).decode().replace("−", "-")
        for k, value in expected.items():
            match = re.search(rf"\b{k}\s*=\s*(-?[\d.]+)", text)
            self.assertIsNotNone(match, text)
            self.assertAlmostEqual(float(match[1]), value, delta=1e-6, msg=k)

    def test_components(self):
        snippets = json.loads((self.doc / ".vscode/mylatex.code-snippets").read_text("utf8"))
        self.assertEqual(len(snippets), len({v["prefix"] for v in snippets.values()}))
        items = [expand(v) for k, v in snippets.items() if k.startswith(("工程", "技术实验"))]
        self.assertEqual(len(items), 31)
        for file in ("data/trace.csv", "data/bench.csv", "data/response.csv", "data/sweep.csv",
                     "figures/route-1.pdf", "figures/route-2.pdf", "codes/replay.yaml"):
            group = "完整技术报告" if file.startswith("figures/") else "研发实验"
            shutil.copyfile(TEMPLATE / "examples" / group / file, self.doc / file)
        meta = self.doc / "metadata.tex"
        meta.write_text(re.sub(r"plots\s*=\s*false", "plots=true", meta.read_text("utf8"))
                        .replace("placement=near", "placement=here"), encoding="utf8")
        self.compile("\n\n".join(items))


if __name__ == "__main__":
    unittest.main(verbosity=2)
