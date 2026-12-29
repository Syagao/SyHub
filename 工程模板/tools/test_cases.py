"""在临时目录验证四种空白文章、汇总选项和独立打包。"""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

from new_case import create, TYPES, SKILL


class Cases(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="mylatex-cases-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def run_tool(self, doc, script, *args):
        result = subprocess.run([sys.executable, "-B", "-X", "utf8", f"tools/{script}.py", *args],
                                cwd=doc, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                encoding="utf8", errors="replace")
        self.assertEqual(result.returncode, 0, result.stdout)
        return result.stdout

    def test_creation(self):
        for name in ("NUL", "a/b", "../x", "a.", ""):
            with self.assertRaises(ValueError):
                create(name, output=self.root)
        with self.assertRaises(ValueError):
            create("bad", "other", self.root)
        for kind in TYPES:
            with self.subTest(kind=kind):
                doc = create("空白 " + kind, kind, self.root, title="A_B & 50% 的记录")
                with self.assertRaises(FileExistsError):
                    create(doc.name, output=self.root)
                self.assertTrue((doc / SKILL / "SKILL.md").is_file())
                for folder in ("figures", "codes", "data"):
                    self.assertFalse(list((doc / folder).iterdir()))
                meta = (doc / "metadata.tex").read_text("utf8")
                self.assertIn(r"\CaseType}{" + kind + "}", meta)
                self.assertNotIn("夹臂", meta)
                msg = self.run_tool(doc, "check_release", "--draft", "--pdf")
                self.assertEqual(msg.count("章节尚未填写正文"), 2)
                self.assertTrue((doc / "main.pdf").read_bytes().startswith(b"%PDF"))

    def test_export(self):
        doc = create("排查回放", "debug", self.root)
        meta = doc / "metadata.tex"
        meta.write_text(meta.read_text("utf8").replace("false,diagnosis=false", "true,diagnosis=true")
                        .replace("{草稿}", "{正式发布}"), encoding="utf8")
        (doc / "chapters/01-background.tex").write_text(r"\chapter{现场}只做离线回放。", encoding="utf8")
        (doc / "chapters/02-evolution.tex").write_text(r"""\chapter{回放}
\CaseQuestion{a}{第一帧呢？}[核对初值。]
\CaseChange{V1}{记录初值。}
\CaseQuestion{b}{读到了吗？}
\CaseChange{V2}{记录时刻。}
\CaseResult{未验证。}
\CaseSummary
""", encoding="utf8")
        self.run_tool(doc, "export_document", "--release", "--output", "case.zip")
        with zipfile.ZipFile(doc / "case.zip") as z:
            self.assertIn("styles/records.sty", z.namelist())
            self.assertIn("main.pdf", z.namelist())
            z.extractall(self.root / "unpacked")
        self.run_tool(self.root / "unpacked", "check_release")


if __name__ == "__main__":
    unittest.main(verbosity=2)
