#!/usr/bin/env python3
"""Render a graph, tree or architecture as a slide-ready transparent PNG.

Hand-placing more than about six nodes with deck_kit primitives stops being worth
it -- you end up nudging coordinates instead of teaching. Graphviz solves layered
placement properly (dot for hierarchies and pipelines, neato for undirected
topologies), and NetworkX handles the case where the structure comes from data or
an algorithm rather than from you typing it out.

Palette and stroke weights match deck_kit, so a rendered graph sits on a slide
without announcing that a different tool made it. One node can be marked with the
accent colour -- one, because the accent budget is one critical path per slide
(SIG-10, FILT-01).

    # explicit edges, layered top-to-bottom
    python render_graph.py --edges "client>proxy,proxy>app,app>db" --mark db --out figs/arch.png

    # left-to-right pipeline with a marked stage
    python render_graph.py --edges "parse>ir,ir>opt,opt>codegen" --rankdir LR --out figs/pipe.png

    # raw DOT when you need ports, clusters or record shapes
    python render_graph.py --dot mygraph.dot --out figs/x.png

    # from a NetworkX generator or an edge list file
    python render_graph.py --edgelist edges.txt --engine neato --out figs/topology.png

The output is transparent, cropped and 300 DPI. Place it with:
    K.mathImage(s, { path: 'figs/arch.png', x: 1.0, y: 2.2, w: 6.0, h: 3.0 })
(that helper places any PNG; the name is historical).
"""
import argparse, os, shutil, subprocess, tempfile

INK, MUTE, ACCENT, WASH, ACCENT_WASH = "1B1B1E", "8D99AE", "D62828", "EDF2F4", "FBE3E3"


def build_dot(edges, mark=None, rankdir="TB", fontname="Helvetica", shape="box"):
    lines = ["digraph G {",
             f'  rankdir={rankdir}; bgcolor="transparent";',
             f'  node [shape={shape}, style="filled,rounded", fontname="{fontname}",'
             f' fontsize=16, color="#{INK}", fillcolor="#{WASH}", fontcolor="#{INK}",'
             f' penwidth=1.6, margin="0.22,0.14"];',
             f'  edge [color="#{MUTE}", penwidth=1.6, arrowsize=0.8];']
    nodes = []
    for a, b in edges:
        for n in (a, b):
            if n not in nodes:
                nodes.append(n)
    for n in nodes:
        if mark and n == mark:
            lines.append(f'  "{n}" [fillcolor="#{ACCENT_WASH}", color="#{ACCENT}",'
                         f' fontcolor="#{ACCENT}", penwidth=2.2];')
    for a, b in edges:
        hot = mark and (a == mark or b == mark)
        attrs = f' [color="#{ACCENT}", penwidth=2.0]' if hot else ""
        lines.append(f'  "{a}" -> "{b}"{attrs};')
    lines.append("}")
    return "\n".join(lines)


def render_dot(dot_src, out, engine="dot", dpi=300):
    if not shutil.which(engine):
        raise RuntimeError(f"graphviz '{engine}' not on PATH")
    os.makedirs(os.path.dirname(os.path.abspath(out)) or ".", exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".dot", delete=False) as f:
        f.write(dot_src)
        src = f.name
    try:
        subprocess.run([engine, "-Tpng", f"-Gdpi={dpi}", src, "-o", out], check=True)
    finally:
        os.unlink(src)
    return out


def parse_edges(spec):
    out = []
    for pair in spec.split(","):
        pair = pair.strip()
        if not pair:
            continue
        if ">" not in pair:
            raise SystemExit(f"edge '{pair}' must look like a>b")
        a, b = pair.split(">", 1)
        out.append((a.strip(), b.strip()))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--edges", help='comma separated: "a>b,b>c"')
    ap.add_argument("--edgelist", help="file with one 'a b' pair per line")
    ap.add_argument("--dot", help="raw .dot file, used verbatim")
    ap.add_argument("--mark", help="node to render in the accent colour")
    ap.add_argument("--rankdir", default="TB", choices=["TB", "LR", "BT", "RL"])
    ap.add_argument("--shape", default="box", help="box | ellipse | circle | record")
    ap.add_argument("--engine", default="dot", help="dot (layered) | neato (spring) | circo")
    ap.add_argument("--dpi", type=int, default=300)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    if a.dot:
        src = open(a.dot).read()
    else:
        if a.edgelist:
            edges = [tuple(l.split()[:2]) for l in open(a.edgelist) if l.strip()]
        elif a.edges:
            edges = parse_edges(a.edges)
        else:
            ap.error("give --edges, --edgelist or --dot")
        src = build_dot(edges, a.mark, a.rankdir, shape=a.shape)
    print(render_dot(src, a.out, a.engine, a.dpi))


if __name__ == "__main__":
    main()
