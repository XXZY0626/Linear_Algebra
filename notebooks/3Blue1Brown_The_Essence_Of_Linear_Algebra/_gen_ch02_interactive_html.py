"""Generate self-contained interactive 3D HTML for Ch2 (Obsidian embed + GitHub Pages).

Plotly.js is stored once under assets/figures/vendor/ and mirrored to
docs/interactive/ch02/vendor/ for Pages (publish from /docs).
"""
from __future__ import annotations

import json
import shutil
import urllib.request
from pathlib import Path

import numpy as np

PLOTLY_URL = "https://cdn.plot.ly/plotly-2.27.0.min.js"
PLOTLY_NAME = "plotly-2.27.0.min.js"


def repo_root() -> Path:
    here = Path(__file__).resolve().parent
    for folder in (here, *here.parents):
        if (folder / "assets").is_dir() and (folder / "notebooks").is_dir():
            return folder
    raise FileNotFoundError("请在 Linear_Algebra 仓库内运行")


ROOT = repo_root()
FIG = ROOT / "assets" / "figures"
VENDOR = FIG / "vendor"
DOCS = ROOT / "docs" / "interactive" / "ch02"
DOCS_VENDOR = DOCS / "vendor"

for d in (FIG, VENDOR, DOCS, DOCS_VENDOR):
    d.mkdir(parents=True, exist_ok=True)


def ensure_plotly() -> Path:
    dest = VENDOR / PLOTLY_NAME
    if dest.exists() and dest.stat().st_size > 100_000:
        print("reuse", dest)
        return dest
    print("download", PLOTLY_URL)
    urllib.request.urlretrieve(PLOTLY_URL, dest)
    print("saved", dest, "bytes", dest.stat().st_size)
    return dest


plotly_path = ensure_plotly()
shutil.copy2(plotly_path, DOCS_VENDOR / PLOTLY_NAME)

v = np.array([1.2, 0.2, 0.1])
w = np.array([0.2, 1.1, 0.3])
u = np.array([0.3, 0.2, 1.4])
scale = 1.6
plane_pts = np.array(
    [
        -scale * v - scale * w,
        scale * v - scale * w,
        scale * v + scale * w,
        -scale * v + scale * w,
    ]
)
plane_surface = {
    "type": "mesh3d",
    "x": plane_pts[:, 0].tolist(),
    "y": plane_pts[:, 1].tolist(),
    "z": plane_pts[:, 2].tolist(),
    "i": [0, 0],
    "j": [1, 2],
    "k": [2, 3],
    "color": "#2ca02c",
    "opacity": 0.28,
    "name": "span plane",
    "showlegend": True,
}
layout = {
    "title": "",
    "margin": {"l": 0, "r": 0, "t": 40, "b": 0},
    "scene": {
        "xaxis": {"range": [-2.2, 2.2], "title": "x"},
        "yaxis": {"range": [-2.2, 2.2], "title": "y"},
        "zaxis": {"range": [-2.2, 2.2], "title": "z"},
        "aspectmode": "cube",
    },
    "legend": {"x": 0, "y": 1},
}

CSS = """
  body { font-family: system-ui, sans-serif; margin: 12px; background: #fafafa; color: #222; }
  h1 { font-size: 1.1rem; margin: 0 0 8px; }
  .hint { color: #555; font-size: 0.9rem; margin-bottom: 10px; }
  .sliders { display: flex; gap: 18px; flex-wrap: wrap; margin-bottom: 8px; align-items: center; }
  label { font-size: 0.95rem; }
  input[type=range] { width: 170px; vertical-align: middle; }
  #plot { width: 100%; height: 520px; background: white; border: 1px solid #ddd; border-radius: 8px; }
  code { background: #eee; padding: 1px 4px; border-radius: 3px; }
"""


def html_plane(script_src: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Ch2 · 两向量张成平面（互动）</title>
<script src="{script_src}"></script>
<style>{CSS}</style>
</head>
<body>
  <h1>两向量张成平面 · 拖动标量看线性组合终点</h1>
  <p class="hint">鼠标拖动画布可旋转；滚轮缩放。终点 <code>a v + b w</code> 落在绿色平面上（两向量的 span）。</p>
  <div class="sliders">
    <label>a = <span id="aVal">0.80</span> <input id="a" type="range" min="-1.5" max="1.5" step="0.05" value="0.8"/></label>
    <label>b = <span id="bVal">0.50</span> <input id="b" type="range" min="-1.5" max="1.5" step="0.05" value="0.5"/></label>
  </div>
  <div id="plot"></div>
<script>
const v = {json.dumps(v.tolist())};
const w = {json.dumps(w.tolist())};
const plane = {json.dumps(plane_surface)};
const layout = {json.dumps(layout)};
layout.title = 'span{{v, w}} = plane through origin';
function point(a,b){{
  return [a*v[0]+b*w[0], a*v[1]+b*w[1], a*v[2]+b*w[2]];
}}
function traces(a,b){{
  const p = point(a,b);
  return [
    plane,
    {{type:'scatter3d', mode:'lines', x:[0,v[0]], y:[0,v[1]], z:[0,v[2]], line:{{width:8,color:'#1f77b4'}}, name:'v'}},
    {{type:'scatter3d', mode:'lines', x:[0,w[0]], y:[0,w[1]], z:[0,w[2]], line:{{width:8,color:'#ff7f0e'}}, name:'w'}},
    {{type:'scatter3d', mode:'markers', x:[p[0]], y:[p[1]], z:[p[2]], marker:{{size:6,color:'#2ca02c'}}, name:'a v + b w'}},
  ];
}}
function redraw(){{
  const a = +document.getElementById('a').value;
  const b = +document.getElementById('b').value;
  document.getElementById('aVal').textContent = a.toFixed(2);
  document.getElementById('bVal').textContent = b.toFixed(2);
  Plotly.react('plot', traces(a,b), layout, {{responsive:true, displayModeBar:true}});
}}
document.getElementById('a').addEventListener('input', redraw);
document.getElementById('b').addEventListener('input', redraw);
redraw();
</script>
</body>
</html>
"""


def html_sweep(script_src: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Ch2 · 第三向量扫空间（互动）</title>
<script src="{script_src}"></script>
<style>{CSS}</style>
</head>
<body>
  <h1>第三向量 · 调 c 看是否离开平面</h1>
  <p class="hint">绿色半透明是 <code>span{{v,w}}</code>。红色 <code>u</code> 指向平面外。调 <code>c</code>：c≈0 时终点在平面上；|c| 增大则离开平面——三个标量一起可扫满空间。</p>
  <div class="sliders">
    <label>a = <span id="aVal">0.40</span> <input id="a" type="range" min="-1.2" max="1.2" step="0.05" value="0.4"/></label>
    <label>b = <span id="bVal">0.30</span> <input id="b" type="range" min="-1.2" max="1.2" step="0.05" value="0.3"/></label>
    <label>c = <span id="cVal">0.00</span> <input id="c" type="range" min="-1.2" max="1.2" step="0.05" value="0.0"/></label>
  </div>
  <div id="plot"></div>
<script>
const v = {json.dumps(v.tolist())};
const w = {json.dumps(w.tolist())};
const u = {json.dumps(u.tolist())};
const plane = {json.dumps(plane_surface)};
const layout = {json.dumps(layout)};
layout.title = 'a v + b w + c u';
function point(a,b,c){{
  return [a*v[0]+b*w[0]+c*u[0], a*v[1]+b*w[1]+c*u[1], a*v[2]+b*w[2]+c*u[2]];
}}
function traces(a,b,c){{
  const p = point(a,b,c);
  return [
    plane,
    {{type:'scatter3d', mode:'lines', x:[0,v[0]], y:[0,v[1]], z:[0,v[2]], line:{{width:7,color:'#1f77b4'}}, name:'v'}},
    {{type:'scatter3d', mode:'lines', x:[0,w[0]], y:[0,w[1]], z:[0,w[2]], line:{{width:7,color:'#ff7f0e'}}, name:'w'}},
    {{type:'scatter3d', mode:'lines', x:[0,u[0]], y:[0,u[1]], z:[0,u[2]], line:{{width:7,color:'#d62728'}}, name:'u (out)'}},
    {{type:'scatter3d', mode:'markers', x:[p[0]], y:[p[1]], z:[p[2]], marker:{{size:6,color:'#2ca02c'}}, name:'a v+b w+c u'}},
  ];
}}
function redraw(){{
  const a = +document.getElementById('a').value;
  const b = +document.getElementById('b').value;
  const c = +document.getElementById('c').value;
  document.getElementById('aVal').textContent = a.toFixed(2);
  document.getElementById('bVal').textContent = b.toFixed(2);
  document.getElementById('cVal').textContent = c.toFixed(2);
  Plotly.react('plot', traces(a,b,c), layout, {{responsive:true, displayModeBar:true}});
}}
['a','b','c'].forEach(id => document.getElementById(id).addEventListener('input', redraw));
redraw();
</script>
</body>
</html>
"""


# Vault / Obsidian: script relative to HTML in assets/figures/
plane_name = "3b1b_ch02_span_3d_plane_interactive.html"
sweep_name = "3b1b_ch02_span_3d_sweep_interactive.html"

(FIG / plane_name).write_text(html_plane(f"vendor/{PLOTLY_NAME}"), encoding="utf-8")
(FIG / sweep_name).write_text(html_sweep(f"vendor/{PLOTLY_NAME}"), encoding="utf-8")

# GitHub Pages (/docs): same files under docs/interactive/ch02/
(DOCS / plane_name).write_text(html_plane(f"vendor/{PLOTLY_NAME}"), encoding="utf-8")
(DOCS / sweep_name).write_text(html_sweep(f"vendor/{PLOTLY_NAME}"), encoding="utf-8")

index = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Linear Algebra · Interactive</title>
<style>
  body { font-family: system-ui, sans-serif; max-width: 40rem; margin: 2rem auto; padding: 0 1rem; line-height: 1.5; }
  a { color: #0969da; }
  code { background: #f3f4f6; padding: 0.1em 0.35em; border-radius: 4px; }
</style>
</head>
<body>
  <h1>Linear Algebra · 互动图</h1>
  <p>GitHub 仓库里的 <code>.md</code> 预览不能跑 JavaScript。三维互动请打开下列页面（需已启用 Pages：Source = <code>/docs</code>）。</p>
  <h2>Chapter 2 · Span</h2>
  <ul>
    <li><a href="interactive/ch02/3b1b_ch02_span_3d_plane_interactive.html">两向量张成平面</a></li>
    <li><a href="interactive/ch02/3b1b_ch02_span_3d_sweep_interactive.html">第三向量扫空间</a></li>
  </ul>
  <p>对应笔记：<code>notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Bases.md</code></p>
</body>
</html>
"""
(ROOT / "docs" / "index.html").write_text(index, encoding="utf-8")

print("wrote figures:", FIG / plane_name)
print("wrote figures:", FIG / sweep_name)
print("wrote docs:", DOCS)
print("wrote docs/index.html")
