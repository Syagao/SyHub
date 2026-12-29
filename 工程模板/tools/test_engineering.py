"""python -B tools/test_engineering.py。需要 XeLaTeX、pdftotext 和 Python 3.9+。"""
import json
from pathlib import Path
import re
import shutil
import sys
import subprocess
import tempfile
import unittest
import zipfile

from check_release import check
from new_case import create, ROOT


def expand(item):
    fields = {}

    def first(match):
        fields[match[1]] = match[2]
        return match[2]

    text = re.sub(r"\$\{(\d+):([^}]*)\}", first, "\n".join(item["body"]))
    return re.sub(r"\$(\d+)", lambda m: fields[m[1]], text)


class Engineering(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.doc = create("回放", output=tmp.name)
        self.chapter = self.doc / "chapters/02-evolution.tex"
        (self.doc / "chapters/01-background.tex").write_text(
            r"\chapter{回放}以下为模拟数据。", encoding="utf8")

    def compile(self, body):
        self.chapter.write_text(r"\chapter{测试}" + "\n" + body, encoding="utf8")
        with tempfile.TemporaryDirectory(dir=self.doc) as tmp:
            self.assertEqual(check(Path(tmp).relative_to(self.doc), root=self.doc,
                                   draft=True, save_pdf=True), 0)
        return subprocess.check_output(["pdftotext", "-layout", "-enc", "UTF-8",
                                        str(self.doc / "main.pdf"), "-"]).decode("utf8")

    def test_stats(self):
        file = self.doc / "data/run_time.csv"
        file.write_text("test_val,base\n" + "".join(f"{i * 2}e0,{i}\n" for i in range(20, 0, -1)),
                        encoding="utf8")
        text = self.compile(r"""
\CaseCSVStats[higher][2]{data/run_time.csv}{base}{test_val}{Hz}{吞吐量}{tab:rate}
\CaseReadMetric{data/run_time.csv}{base}{p95}{\Rank}
Rank=\Rank, zero=\CaseGain{0}{1}, down=\CaseGain{10}{12}.
""")
        for x in ("10.50", "21.00", "19.00", "38.00", "11.98", "23.96", "Rank=19",
                  "zero=—", "down=−20.0%"):
            self.assertIn(x, text)
        self.assertEqual(text.count("+100.0%"), 5)
        for data, msg in (("a,b\n0,\n", "Invalid number"), ("a,b\n1,2,3\n", "field count"),
                          ("a,a\n1,2\n", "Duplicate column"), ("a,b\n", "No data"),
                          ("a,z\n1,2\n", "Missing column")):
            file.write_text(data, encoding="utf8")
            with self.subTest(data=data):
                with self.assertRaises(RuntimeError) as error:
                    self.compile(r"\CaseCSVStats{data/run_time.csv}{a}{b}{ms}{时间}{tab:t}")
                # MiKTeX 在固定列宽处折行，有时会把单词切成两截。
                self.assertIn(msg.replace(" ", ""), re.sub(r"\s", "", str(error.exception)))

    def test_snippets_and_archive(self):
        items = json.loads((self.doc / ".vscode/mylatex.code-snippets").read_text("utf8"))
        self.assertEqual(len(items), len({item["prefix"] for item in items.values()}))
        snippets = [expand(v) for key, v in items.items() if key.startswith("工程研发 ")]
        self.assertEqual(len(snippets), 12)
        for name in ("data/trace.csv", "codes/replay.yaml", "codes/replay.txt"):
            shutil.copyfile(ROOT / "examples/研发实验" / name, self.doc / name)
        meta = self.doc / "metadata.tex"
        meta.write_text(meta.read_text("utf8").replace("plots=false", "plots=true"), encoding="utf8")
        text = self.compile("\n\n".join(snippets) + r"""
\CaseLogFile[2][4]{codes/replay.txt}[id=second,mark={3}]
\CaseLogRef{second}{3}，\CodeLineRef{cfg:replay}{3}。
""")
        self.assertIn("+52.5%", text)
        self.assertNotIn("??", text)
        subprocess.run([sys.executable, "-B", "-X", "utf8", "tools/export_document.py", "--output", "test.zip"],
                       cwd=self.doc, check=True)
        with zipfile.ZipFile(self.doc / "test.zip") as archive:
            for path in ("styles/engineering.sty", "styles/statistics.sty", "codes/replay.yaml",
                         "data/trace.csv", "main.pdf"):
                self.assertIn(path, archive.namelist())


if __name__ == "__main__":
    unittest.main(verbosity=2)
