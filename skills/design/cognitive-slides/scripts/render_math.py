#!/usr/bin/env python3
"""Render LaTeX maths to a transparent, high-DPI PNG for placing on a slide.

pptxgenjs cannot typeset maths, so notation has to arrive as an image. Two engines:

  latex     real pdflatex + standalone + amsmath -> pdftocairo. Full LaTeX:
            bmatrix, align, cases, \\pmod, custom macros. Use this when it exists.
  mathtext  matplotlib's built-in parser. No TeX install needed, no environments
            (no bmatrix, no align). Fallback only.

The engine is auto-detected unless you force one. Auto means the same script works
in a container with texlive and in one without, which matters because you will not
always control the machine.

    python render_math.py "\\nabla_\\theta L(\\theta)" figs/grad.png
    python render_math.py --batch eqs.json --outdir figs/ --color 1B1B1E
    python render_math.py --engine mathtext "x^2" out.png

eqs.json: [{"id": "grad", "tex": "\\nabla_\\theta L(\\theta)", "size": 44}, ...]

Two rules that are not optional:
  * 300 DPI minimum. A 96 DPI equation beside crisp vector text reads as sloppy.
  * The variable names here must match the variable names in your code block,
    character for character (MATH-02). Rendering is the easy half.
"""
import argparse, json, os, shutil, subprocess, tempfile

PREAMBLE = r"""\documentclass[preview,border=2pt]{standalone}
\usepackage{amsmath,amssymb,amsfonts,bm}
\usepackage[dvipsnames]{xcolor}
\begin{document}
\color[HTML]{%s}
%s
\end{document}
"""


def has_latex():
    return shutil.which("pdflatex") and shutil.which("pdftocairo")


def render_latex(tex, path, size=44, color="1B1B1E", dpi=300):
    """size maps to a LaTeX size command; standalone crops to content either way."""
    cmd = {True: r"\huge", False: r"\Large"}[size >= 40]
    body = f"{cmd} ${tex}$" if not tex.lstrip().startswith(("\\begin", "$")) else f"{cmd} {tex}"
    with tempfile.TemporaryDirectory() as d:
        src = os.path.join(d, "eq.tex")
        open(src, "w").write(PREAMBLE % (color.lstrip("#"), body))
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
                            "-output-directory", d, src],
                           capture_output=True, text=True)
        pdf = os.path.join(d, "eq.pdf")
        if r.returncode != 0 or not os.path.exists(pdf):
            log = os.path.join(d, "eq.log")
            tail = open(log).read()[-800:] if os.path.exists(log) else r.stdout[-800:]
            raise RuntimeError(f"pdflatex failed on: {tex}\n{tail}")
        os.makedirs(os.path.dirname(os.path.abspath(path)) or ".", exist_ok=True)
        stem = path[:-4] if path.endswith(".png") else path
        subprocess.run(["pdftocairo", "-png", "-transp", "-r", str(dpi),
                        "-singlefile", pdf, stem], check=True)
    return path


def render_mathtext(tex, path, size=44, color="1B1B1E", dpi=300):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    if not tex.startswith("$"):
        tex = f"${tex}$"
    fig = plt.figure(figsize=(0.01, 0.01))
    fig.patch.set_alpha(0.0)
    fig.text(0, 0, tex, fontsize=size, color=f"#{color.lstrip('#')}")
    try:
        fig.savefig(path, dpi=dpi, transparent=True, bbox_inches="tight", pad_inches=0.02)
    except ValueError as e:
        plt.close(fig)
        raise RuntimeError(
            f"mathtext cannot parse this: {tex}\n"
            "mathtext has no environments and a reduced macro set (no \\pmod, no bmatrix, "
            "no align). Install texlive and rerun with --engine latex, or rewrite the "
            "expression in plain notation.") from e
    plt.close(fig)
    return path


def render(tex, path, size=44, color="1B1B1E", dpi=300, engine="auto"):
    if engine == "auto":
        engine = "latex" if has_latex() else "mathtext"
    if engine == "latex":
        return render_latex(tex, path, size, color, dpi)
    return render_mathtext(tex, path, size, color, dpi)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tex", nargs="?")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--size", type=int, default=44)
    ap.add_argument("--color", default="1B1B1E")
    ap.add_argument("--dpi", type=int, default=300)
    ap.add_argument("--engine", choices=["auto", "latex", "mathtext"], default="auto")
    ap.add_argument("--batch")
    ap.add_argument("--outdir", default=".")
    a = ap.parse_args()

    if a.batch:
        os.makedirs(a.outdir, exist_ok=True)
        for it in json.load(open(a.batch)):
            p = os.path.join(a.outdir, f"{it['id']}.png")
            render(it["tex"], p, it.get("size", a.size), it.get("color", a.color),
                   it.get("dpi", a.dpi), a.engine)
            print(p)
        return
    if not (a.tex and a.out):
        ap.error("give TEX and OUT, or --batch")
    print(render(a.tex, a.out, a.size, a.color, a.dpi, a.engine))


if __name__ == "__main__":
    main()
