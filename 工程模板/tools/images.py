"""从技术模板目录运行。svg 预转换矢量图，check 检查成稿中各位图的有效分辨率。"""
import argparse
from math import hypot
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".build"
if (CACHE / "image-tools").is_dir():
    sys.path.insert(0, str(CACHE / "image-tools"))


def convert(inputs):
    sources = set()
    for name in inputs:
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT) or not path.exists():
            raise ValueError(f"请指定技术模板内的 SVG 文件或文件夹：{name}")
        for svg in path.rglob("*") if path.is_dir() else [path]:
            if svg.suffix.lower() == ".svg" and svg.is_file():
                sources.add(svg.resolve().relative_to(ROOT))
    if not sources:
        raise ValueError("没有找到 SVG 文件")
    for rel in sorted(sources):
        output = CACHE / "svg" / (str(rel) + ".pdf")
        output.parent.mkdir(parents=True, exist_ok=True)
        with pymupdf.open(stream=(ROOT / rel).read_bytes(), filetype="svg") as svg:
            pdf = svg.convert_to_pdf()
        with pymupdf.open(stream=pdf, filetype="pdf") as result:
            if len(result) != 1 or result[0].rect.is_empty:
                raise ValueError(f"SVG 转换失败：{rel}")
        output.write_bytes(pdf)
        print(f"{rel} -> {output.relative_to(ROOT)}")
    return 0


def check(name, minimum):
    count = low = 0
    with pymupdf.open(ROOT / name) as pdf:
        if not pdf.is_pdf:
            raise ValueError("请指定编译后的 PDF")
        for page in pdf:
            for item in page.get_image_info():
                # 两个基向量长度是放到纸上的宽高（PDF 点），旋转后仍有效。
                a, b, c, d, _, _ = item["transform"]
                width, height = hypot(a, b), hypot(c, d)
                if min(width, height) == 0:
                    continue
                count += 1
                x, y = item["width"] * 72 / width, item["height"] * 72 / height
                if min(x, y) < minimum - 0.01:
                    low += 1
                    print(f"第 {page.number + 1} 页，图像对象 {item['number']}，"
                          f"{item['width']}×{item['height']} px，{x:.1f}×{y:.1f} ppi")
    print(f"共检查 {count} 处位图，低于 {minimum} ppi 的有 {low} 处。矢量路径不计入。")
    return int(low > 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="task", required=True)
    svg = sub.add_parser("svg", help="将 SVG 转换到 .build/svg，保留原目录结构")
    svg.add_argument("inputs", nargs="*", default=["figures"])
    audit = sub.add_parser("check", help="检查 PDF 里的位图，低于阈值时返回 1")
    audit.add_argument("pdf", nargs="?", default="main.pdf")
    audit.add_argument("--min-ppi", type=int, default=200)
    args = parser.parse_args()
    if args.task == "svg":
        return convert(args.inputs)
    if args.min_ppi <= 0:
        parser.error("--min-ppi 应为正整数")
    return check(args.pdf, args.min_ppi)


if __name__ == "__main__":
    try:
        import pymupdf
    except ImportError:
        sys.exit("请运行 python -m pip install --target .build/image-tools pymupdf")
    try:
        sys.exit(main())
    except (ValueError, RuntimeError, OSError) as error:
        print(error, file=sys.stderr)
        sys.exit(2)
