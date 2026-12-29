"""python -B tools/test_robotics.py，在独立新建的两种文档中验证时序及几何示例。"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from new_document import ROOT, create as report

sys.path.insert(0, str(ROOT / "工程模板/tools"))
from new_case import create as case

PAIRS = [(256, 264), (264, 256), (0, 1), (2047, 2047), (0, 2047), (1024, 1025)]


def arbitration(a, b):
    # 独立计算较小标识符的位流。连续五个同电平后插入反码。
    stream = ""
    sent_a = sent_b = ""
    active_a = active_b = True
    for bit_a, bit_b in zip(f"0{a:011b}", f"0{b:011b}"):
        sent_a += bit_a if active_a else "z"
        sent_b += bit_b if active_b else "z"
        stream += min(sent_a[-1], sent_b[-1])
        active_a = active_a and bit_a == stream[-1]
        active_b = active_b and bit_b == stream[-1]
        if stream.endswith(("00000", "11111")):
            stuff = "1" if stream[-1] == "0" else "0"
            stream += stuff
            sent_a += stuff if active_a else "z"
            sent_b += stuff if active_b else "z"
    return f"{sent_a}/{sent_b}/{stream}"


def check(doc, chapter):
    meta = doc / "metadata.tex"
    meta.write_text(meta.read_text("utf8").replace("robotics=false", "robotics=true")
                    .replace("science=false", "science=true"), "utf8")
    samples = [r"\chapter{机器人与时序}", r"\ExplSyntaxOn"]
    for a, b in PAIRS:
        samples.extend([rf"\__rb_can:nn {{{a}}}{{{b}}}",
                        r"\iow_term:x {CANTEST=\l__rb_tx_tl/\l__rb_rx_tl/\l__rb_bus_tl}"])
    samples.append(r"\ExplSyntaxOff")
    # 检查不同极性、相位下生成的时钟和传输窗口。
    samples.append(r"""
\NewCommandCopy{\oldSignal}{\ReportSignal}
\RenewDocumentCommand{\ReportSignal}{O{} m m}{\typeout{SIGTEST=#3}\oldSignal[#1]{#2}{#3}}
\begin{ReportDiagram}{几何边界}{fig:turn}
  \ReportTurn{line}{(0,0)}{0}{2}{0}{1}
  \ReportTurn{right}{(line-end)}{0}{2}{-30}{2}
  \ReportChassis[-30]{car}{(line-end)}{0}{3}{1.6}{2}{1.4}
  \ReportSweep{right-center}{car-left}{-30}
  \ReportArm{a}{(0,0)}{0}{1/20,1/30,1/-15}
  \ReportLidar[8]{(a-tip)}{15}{360}{0}{1}
  \ReportCamera{(a-tip)}{15}{60}{0}{1}
\end{ReportDiagram}
\begin{ReportDiagram}{串口}{fig:uart}\ReportUART{83}\end{ReportDiagram}
""")
    expected = ["10" + f"{83:08b}"[::-1] + "11"]
    for mode in range(4):
        samples.append(rf"\begin{{ReportDiagram}}{{模式 {mode}}}{{fig:m{mode}}}"
                       rf"\ReportSPI[{mode}]{{150}}{{53}}\end{{ReportDiagram}}")
        idle, phase = divmod(mode, 2)
        clock = "".join(str(idle ^ int(3 <= t < 18 and t % 2 == 1)) for t in range(21))
        expected.extend(["1" + "0"*19 + "1", clock])
        for byte in (150, 53):
            expected.append("z"*(2+phase) + "".join(bit*2 for bit in f"{byte:08b}") + "z"*(3-phase))
    (doc / "chapters" / chapter).write_text("\n".join(samples), "utf8")
    (doc / ".build").mkdir(exist_ok=True)
    for _ in range(2):
        run = subprocess.run(["xelatex", "--disable-installer", "-output-directory=.build",
                              "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                             cwd=doc, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=35)
        if run.returncode:
            raise RuntimeError(run.stdout[-1300:].decode("utf8", errors="replace"))
    log = (doc / ".build/main.log").read_text("utf8", errors="replace")
    assert re.findall(r"CANTEST=([01z/]+)", log) == [arbitration(*pair) for pair in PAIRS]
    actual = re.findall(r"SIGTEST=([01z]+)", log)
    assert actual == expected, actual
    assert not re.search(r"Overfull|Missing character|undefined references", log)


if __name__ == "__main__":
    for name, factory, chapter in [("技术模板", report, "01-overview.tex"),
                                   ("工程模板", case, "01-background.tex")]:
        build = ROOT / name / ".build"
        build.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=build) as tmp:
            check(factory("时序验证", output=Path(tmp)), chapter)
        print(name, "几何、UART、四种 SPI 模式、六组 CAN 仲裁通过")
