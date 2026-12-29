"""运行 python -B tools/test_documents.py，使用临时目录验证创建、检查、打包与独立编译。"""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

from new_document import create


class Documents(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="mylatex-test-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def tool(self, doc, name, *args, expected=0):
        result = subprocess.run([sys.executable, "-B", "tools/" + name + ".py", *args],
                                cwd=doc, env=dict(os.environ, PYTHONIOENCODING="utf-8"),
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8")
        self.assertEqual(result.returncode, expected, result.stdout)
        return result.stdout

    def test_starters(self):
        for mode in ("technical", "report", "note"):
            with self.subTest(mode=mode):
                doc = create("文档 " + mode, mode, self.root, title="A_B & 50% 的方案")
                self.assertTrue((doc / ".agents/skills/write-mylatex-report/SKILL.md").is_file())
                self.assertFalse((doc / "examples").exists())
                for folder in ("data", "figures", "codes"):
                    self.assertFalse(list((doc / folder).iterdir()))
                files = sorted(p.stem for p in (doc / "chapters").glob("*.tex"))
                self.assertEqual(files, ["01-overview", "02-design", "03-summary"]
                                 if mode == "technical" else ["01-main"])
                self.assertNotIn("移动机器人", (doc / "metadata.tex").read_text("utf-8"))
                with self.assertRaises(FileExistsError):
                    create(doc.name, output=self.root)
                output = self.tool(doc, "check_release", "--draft", "--pdf")
                self.assertIn("起始章节尚未填写", output)
                self.assertTrue((doc / "main.pdf").read_bytes().startswith(b"%PDF"))
        for name in ("../escape", "D:folder", "NUL", "bad.", "a/b"):
            with self.assertRaises(ValueError):
                create(name, output=self.root)

    def test_failures(self):
        doc = create("检查", output=self.root)
        chapter = doc / "chapters/01-overview.tex"
        chapter.write_text(r"""\chapter{核对}
待填写。见\ref{bad-ref}。
\ReportImage{missing-figure.pdf}{缺失图}{fig:missing}
\noindent\hbox to 4pt{这行故意越界}\par
""", encoding="utf-8")
        (doc / "main.pdf").write_bytes(b"previous")
        output = self.tool(doc, "check_release", "--pdf", expected=1)
        for message in ("待填写", "bad-ref", "Missing image", "Overfull", "尚未设为"):
            self.assertIn(message, output)
        self.assertEqual((doc / "main.pdf").read_bytes(), b"previous")
        chapter.write_text(r"\input{chapters/not-found}", encoding="utf-8")
        output = self.tool(doc, "check_release", "--draft", expected=2)
        self.assertIn("not-found", output)

    def test_release_archive(self):
        doc = create("交付", output=self.root)
        meta = doc / "metadata.tex"
        meta.write_text(meta.read_text("utf-8").replace("{草稿}", "{正式发布}")
                        .replace("bibliography=false", "bibliography=true"), encoding="utf-8")
        (doc / "references.bib").write_text(
            "@book{test,author={Test, A.},title={Reference},year={2025}}", encoding="utf-8")
        (doc / "chapters/01-overview.tex").write_text(
            r"\chapter{方法}\label{chap:test}见第~\ref{chap:test}~章和文献\cite{test}。", encoding="utf-8")
        for key in ("02-design", "03-summary"):
            with (doc / f"chapters/{key}.tex").open("a", encoding="utf-8") as out:
                out.write("已完成验证。\n")
        (doc / ".env").write_text("exclude", encoding="utf-8")
        (doc / "main.pdf").write_bytes(b"previous")
        self.tool(doc, "export_document", "--release", "--output", "out.zip")
        with zipfile.ZipFile(doc / "out.zip") as archive:
            self.assertNotIn(".env", archive.namelist())
            self.assertFalse(any(p.endswith((".log", ".aux", ".zip")) for p in archive.namelist()))
            self.assertTrue(archive.read("main.pdf").startswith(b"%PDF"))
            archive.extractall(self.root / "reopen")
        self.tool(self.root / "reopen", "check_release")
        self.tool(doc, "export_document", "--output", "out.zip", expected=2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
