"""Generate self-contained interactive 3D HTML for Ch2 (Obsidian embed + GitHub Pages).

Plotly.js is stored once under assets/figures/vendor/ and mirrored to
docs/interactive/ch02/vendor/ for Pages (publish from /docs).

Visual language (plane demo): basis arrows v/w + parallelogram of a·v and b·w
so the green tip is visibly a·v + b·w, not a floating ball.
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
    "opacity": 0.22,
    "name": "span{v,w}",
    "showlegend": True,
    "hoverinfo": "skip",
}
layout = {
    "title": "",
    "margin": {"l": 0, "r": 0, "t": 36, "b": 0},
    "scene": {
        "xaxis": {"range": [-2.2, 2.2], "title": "x"},
        "yaxis": {"range": [-2.2, 2.2], "title": "y"},
        "zaxis": {"range": [-2.2, 2.2], "title": "z"},
        "aspectmode": "cube",
        "camera": {
            "eye": {"x": 1.55, "y": -1.35, "z": 0.95},
        },
    },
    "legend": {"x": 0, "y": 1, "bgcolor": "rgba(255,255,255,0.75)"},
}

CSS = """
  body { font-family: system-ui, sans-serif; margin: 12px; background: #fafafa; color: #222; }
  h1 { font-size: 1.1rem; margin: 0 0 8px; }
  .hint { color: #555; font-size: 0.9rem; margin-bottom: 10px; line-height: 1.45; }
  .sliders { display: flex; gap: 18px; flex-wrap: wrap; margin-bottom: 8px; align-items: center; }
  label.param { font-size: 0.95rem; display: inline-flex; align-items: center; gap: 4px; }
  input[type=range] { width: 170px; vertical-align: middle; }
  input[type=number] {
    width: 4.4em; margin: 0 2px; padding: 2px 4px; font: inherit;
    vertical-align: middle; border: 1px solid #ccc; border-radius: 4px; background: #fff;
  }
  #plot { width: 100%; height: 520px; background: white; border: 1px solid #ddd; border-radius: 8px; }
  code { background: #eee; padding: 1px 4px; border-radius: 3px; }
  .eq { font-family: ui-monospace, Consolas, monospace; color: #0b5; font-weight: 600; }
"""

# Shared Plotly helpers injected into both pages (no Python f-string braces issues if written as plain JS).
JS_HELPERS = r"""
function add(a,b){ return [a[0]+b[0], a[1]+b[1], a[2]+b[2]]; }
function scale(s,a){ return [s*a[0], s*a[1], s*a[2]]; }
function sub(a,b){ return [a[0]-b[0], a[1]-b[1], a[2]-b[2]]; }
function almostZero(s){ return Math.abs(s) < 1e-6; }
function fmt2(x){ return (Math.round(Number(x) * 100) / 100).toFixed(2); }
function clamp(x, lo, hi){ return Math.min(hi, Math.max(lo, x)); }
/** Bind range#id <-> number#idVal; number accepts exact values (e.g. 0). */
function bindParam(id, onChange){
  const range = document.getElementById(id);
  const num = document.getElementById(id + 'Val');
  if (!range || !num) return;
  const lo = +range.min, hi = +range.max;
  function syncNumFromRange(){ num.value = fmt2(range.value); }
  function applyNumber(){
    let v = parseFloat(String(num.value).trim());
    if (!Number.isFinite(v)) { syncNumFromRange(); return; }
    v = clamp(v, lo, hi);
    const prevStep = range.step;
    range.step = 'any';
    range.value = String(v);
    range.step = prevStep;
    num.value = fmt2(v);
    if (onChange) onChange();
  }
  range.addEventListener('input', function(){ syncNumFromRange(); if (onChange) onChange(); });
  num.addEventListener('change', applyNumber);
  num.addEventListener('keydown', function(e){
    if (e.key === 'Enter') { e.preventDefault(); applyNumber(); num.blur(); }
  });
  syncNumFromRange();
}
function lineTrace(p0, p1, color, width, name, dash, showlegend){
  return {
    type:'scatter3d', mode:'lines',
    x:[p0[0],p1[0]], y:[p0[1],p1[1]], z:[p0[2],p1[2]],
    line:{width:width, color:color, dash: dash || 'solid'},
    name: name || '',
    showlegend: !!showlegend,
    hoverinfo:'name'
  };
}
function coneTip(p0, p1, color, name, showlegend){
  const d = sub(p1, p0);
  const len = Math.hypot(d[0],d[1],d[2]) || 1;
  const s = 0.12;
  return {
    type:'cone',
    x:[p1[0]], y:[p1[1]], z:[p1[2]],
    u:[d[0]/len*s], v:[d[1]/len*s], w:[d[2]/len*s],
    sizemode:'absolute', sizeref:0.14,
    anchor:'tip',
    colorscale:[[0,color],[1,color]],
    showscale:false,
    name: name || '',
    showlegend: !!showlegend,
    hoverinfo:'skip'
  };
}
function labelTrace(p, text, color){
  return {
    type:'scatter3d', mode:'text',
    x:[p[0]], y:[p[1]], z:[p[2]],
    text:[text],
    textposition:'top center',
    textfont:{size:14, color:color, family:'system-ui,sans-serif'},
    showlegend:false, hoverinfo:'skip'
  };
}
function arrow(p0, p1, color, name, width, showlegend){
  if (almostZero(Math.hypot(p1[0]-p0[0], p1[1]-p0[1], p1[2]-p0[2]))) {
    return [lineTrace(p0, p0, color, width, name, 'solid', showlegend)];
  }
  // shorten shaft so cone tip sits on endpoint
  const d = sub(p1, p0);
  const len = Math.hypot(d[0],d[1],d[2]);
  const cut = Math.min(0.10, len*0.22);
  const shaftEnd = add(p0, scale((len-cut)/len, d));
  return [
    lineTrace(p0, shaftEnd, color, width, name, 'solid', showlegend),
    coneTip(p0, p1, color, name, false),
  ];
}
function showErr(msg){
  document.getElementById('plot').innerHTML =
    '<p style="padding:1rem;color:#b00020">' + msg + '</p>';
}
function checkCanvas(){
  const el = document.getElementById('plot');
  if (!el || el.querySelector('p')) return;
  if (!el.querySelector('canvas')) {
    showErr('三维画布未创建（多见于 Obsidian app:// iframe 禁 WebGL）。请升级 vault 内 HTML Embed 到 1.0.3（loopback http），或点笔记下方 Open … in browser。');
  }
}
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
  <h1>两向量张成平面 · 平行四边形看线性组合</h1>
  <p class="hint">
    蓝/橙粗箭头是基向量 <code>v</code>、<code>w</code>。
    调 <code>a</code>/<code>b</code>（拖滑条或在左侧框输入精确值，如 <code>0</code>，回车）时：沿蓝方向走出 <code>a v</code>，沿橙方向走出 <code>b w</code>，
    虚线补成<strong>平行四边形</strong>，绿色合箭头 = <span class="eq" id="eqText">a v + b w</span>。
    拖画布旋转；滚轮缩放。
  </p>
  <div class="sliders">
    <label class="param">a = <input id="aVal" type="number" min="-1.5" max="1.5" step="0.01" value="1.25" title="输入精确值后回车"/> <input id="a" type="range" min="-1.5" max="1.5" step="0.05" value="1.25"/></label>
    <label class="param">b = <input id="bVal" type="number" min="-1.5" max="1.5" step="0.01" value="0.85" title="输入精确值后回车"/> <input id="b" type="range" min="-1.5" max="1.5" step="0.05" value="0.85"/></label>
  </div>
  <div id="plot"></div>
<script>
const v = {json.dumps(v.tolist())};
const w = {json.dumps(w.tolist())};
const plane = {json.dumps(plane_surface)};
const layout = {json.dumps(layout)};
layout.title = '绿箭头 = a·v + b·w（平行四边形对角线）';
{JS_HELPERS}
function traces(a,b){{
  const av = scale(a, v);
  const bw = scale(b, w);
  const p = add(av, bw);
  const O = [0,0,0];
  const out = [plane];

  // Fixed basis arrows (unit look: full v, w)
  out.push(...arrow(O, v, '#1f77b4', '基 v', 7, true));
  out.push(labelTrace(scale(1.08, v), 'v', '#1f77b4'));
  out.push(...arrow(O, w, '#ff7f0e', '基 w', 7, true));
  out.push(labelTrace(scale(1.08, w), 'w', '#ff7f0e'));

  // Scaled legs of the parallelogram
  out.push(...arrow(O, av, '#4c78a8', 'a v', 5, true));
  if (!almostZero(a)) out.push(labelTrace(scale(0.55, av), 'a v', '#4c78a8'));
  out.push(...arrow(O, bw, '#f58518', 'b w', 5, true));
  if (!almostZero(b)) out.push(labelTrace(scale(0.55, bw), 'b w', '#f58518'));

  // Parallelogram completion (dashed): av→p || w, bw→p || v
  out.push(lineTrace(av, p, '#888', 3, '∥ b w', 'dash', true));
  out.push(lineTrace(bw, p, '#888', 3, '∥ a v', 'dash', false));

  // Resultant diagonal
  out.push(...arrow(O, p, '#2ca02c', 'a v + b w', 8, true));
  out.push({{
    type:'scatter3d', mode:'markers',
    x:[p[0]], y:[p[1]], z:[p[2]],
    marker:{{size:3.2, color:'#2ca02c', line:{{width:0.6, color:'#145a32'}}}},
    name:'终点', showlegend:false, hoverinfo:'name'
  }});
  out.push(labelTrace(add(p, scale(0.12, [1,1,1])), 'a v + b w', '#145a32'));

  // origin
  out.push({{
    type:'scatter3d', mode:'markers',
    x:[0], y:[0], z:[0],
    marker:{{size:2.5, color:'#333'}},
    name:'O', showlegend:false, hoverinfo:'name'
  }});
  return out;
}}
function redraw(){{
  const a = +document.getElementById('a').value;
  const b = +document.getElementById('b').value;
  document.getElementById('eqText').textContent =
    '(' + fmt2(a) + ') v + (' + fmt2(b) + ') w';
  if (typeof Plotly === 'undefined') {{
    showErr('Plotly 未加载：请确认 assets/figures/vendor/plotly-*.min.js 存在，并启用 HTML Embed 1.0.3+（loopback http，勿整包塞进 srcdoc）。');
    return;
  }}
  try {{
    Plotly.react('plot', traces(a,b), layout, {{responsive:true, displayModeBar:true}});
  }} catch (err) {{
    showErr('Plotly.react 失败：' + (err && err.message ? err.message : String(err)));
  }}
}}
['a','b'].forEach(function(id){{ bindParam(id, redraw); }});
function boot(){{
  redraw();
  requestAnimationFrame(function(){{
    try {{ Plotly.Plots.resize('plot'); }} catch (_) {{}}
    setTimeout(checkCanvas, 500);
  }});
}}
if (document.readyState === 'complete') boot();
else window.addEventListener('load', boot);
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
  <h1>第三向量 · 平面内平行四边形 + 离开平面的 c u</h1>
  <p class="hint">
    绿半透明是 <code>span{{v,w}}</code>。先在平面内用 <code>a</code>/<code>b</code> 拼平行四边形得到平面上的点，
    再沿红色 <code>u</code>（出平面）走 <code>c u</code>（拖滑条或左侧框输入精确值，如 <code>0</code>，回车）。
    <code>c≈0</code> 时终点在平面上；|<code>c</code>| 增大则离开——三标量可扫满空间。
    合向量：<span class="eq" id="eqText">a v + b w + c u</span>
  </p>
  <div class="sliders">
    <label class="param">a = <input id="aVal" type="number" min="-1.2" max="1.2" step="0.01" value="0.4" title="输入精确值后回车"/> <input id="a" type="range" min="-1.2" max="1.2" step="0.05" value="0.4"/></label>
    <label class="param">b = <input id="bVal" type="number" min="-1.2" max="1.2" step="0.01" value="0.3" title="输入精确值后回车"/> <input id="b" type="range" min="-1.2" max="1.2" step="0.05" value="0.3"/></label>
    <label class="param">c = <input id="cVal" type="number" min="-1.2" max="1.2" step="0.01" value="0.0" title="输入精确值后回车"/> <input id="c" type="range" min="-1.2" max="1.2" step="0.05" value="0.0"/></label>
  </div>
  <div id="plot"></div>
<script>
const v = {json.dumps(v.tolist())};
const w = {json.dumps(w.tolist())};
const u = {json.dumps(u.tolist())};
const plane = {json.dumps(plane_surface)};
const layout = {json.dumps(layout)};
layout.title = '平面内 a v+b w，再沿 u 加 c u';
{JS_HELPERS}
function traces(a,b,c){{
  const av = scale(a, v);
  const bw = scale(b, w);
  const cu = scale(c, u);
  const pPlane = add(av, bw);
  const p = add(pPlane, cu);
  const O = [0,0,0];
  const out = [plane];

  out.push(...arrow(O, v, '#1f77b4', '基 v', 6, true));
  out.push(labelTrace(scale(1.08, v), 'v', '#1f77b4'));
  out.push(...arrow(O, w, '#ff7f0e', '基 w', 6, true));
  out.push(labelTrace(scale(1.08, w), 'w', '#ff7f0e'));
  out.push(...arrow(O, u, '#d62728', '基 u（出平面）', 6, true));
  out.push(labelTrace(scale(1.08, u), 'u', '#d62728'));

  out.push(...arrow(O, av, '#4c78a8', 'a v', 4, true));
  out.push(...arrow(O, bw, '#f58518', 'b w', 4, true));
  out.push(lineTrace(av, pPlane, '#888', 3, '平面平行四边形', 'dash', true));
  out.push(lineTrace(bw, pPlane, '#888', 3, '', 'dash', false));
  out.push({{
    type:'scatter3d', mode:'markers',
    x:[pPlane[0]], y:[pPlane[1]], z:[pPlane[2]],
    marker:{{size:2.8, color:'#888'}},
    name:'a v+b w（在平面）', showlegend:true, hoverinfo:'name'
  }});

  // lift off the plane along u
  out.push(lineTrace(pPlane, p, '#d62728', 5, 'c u', 'solid', true));
  if (!almostZero(c)) {{
    out.push(...arrow(pPlane, p, '#d62728', '', 4, false));
  }}

  out.push(...arrow(O, p, '#2ca02c', 'a v+b w+c u', 7, true));
  out.push({{
    type:'scatter3d', mode:'markers',
    x:[p[0]], y:[p[1]], z:[p[2]],
    marker:{{size:3.2, color:'#2ca02c', line:{{width:0.6, color:'#145a32'}}}},
    name:'终点', showlegend:false, hoverinfo:'name'
  }});
  out.push(labelTrace(add(p, [0.1,0.1,0.1]), 'a v+b w+c u', '#145a32'));
  out.push({{
    type:'scatter3d', mode:'markers',
    x:[0], y:[0], z:[0],
    marker:{{size:2.5, color:'#333'}},
    name:'O', showlegend:false, hoverinfo:'name'
  }});
  return out;
}}
function redraw(){{
  const a = +document.getElementById('a').value;
  const b = +document.getElementById('b').value;
  const c = +document.getElementById('c').value;
  document.getElementById('eqText').textContent =
    '(' + fmt2(a) + ') v + (' + fmt2(b) + ') w + (' + fmt2(c) + ') u';
  if (typeof Plotly === 'undefined') {{
    showErr('Plotly 未加载：请确认 assets/figures/vendor/plotly-*.min.js 存在，并启用 HTML Embed 1.0.3+（loopback http，勿整包塞进 srcdoc）。');
    return;
  }}
  try {{
    Plotly.react('plot', traces(a,b,c), layout, {{responsive:true, displayModeBar:true}});
  }} catch (err) {{
    showErr('Plotly.react 失败：' + (err && err.message ? err.message : String(err)));
  }}
}}
['a','b','c'].forEach(function(id){{ bindParam(id, redraw); }});
function boot(){{
  redraw();
  requestAnimationFrame(function(){{
    try {{ Plotly.Plots.resize('plot'); }} catch (_) {{}}
    setTimeout(checkCanvas, 500);
  }});
}}
if (document.readyState === 'complete') boot();
else window.addEventListener('load', boot);
</script>
</body>
</html>
"""


plane_name = "3b1b_ch02_span_3d_plane_interactive.html"
sweep_name = "3b1b_ch02_span_3d_sweep_interactive.html"

(FIG / plane_name).write_text(html_plane(f"vendor/{PLOTLY_NAME}"), encoding="utf-8")
(FIG / sweep_name).write_text(html_sweep(f"vendor/{PLOTLY_NAME}"), encoding="utf-8")

(DOCS / plane_name).write_text(html_plane(f"vendor/{PLOTLY_NAME}"), encoding="utf-8")
(DOCS / sweep_name).write_text(html_sweep(f"vendor/{PLOTLY_NAME}"), encoding="utf-8")

index = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Linear Algebra · Interactive</title>
<style>
  body {{ font-family: system-ui, sans-serif; max-width: 40rem; margin: 2rem auto; padding: 0 1rem; line-height: 1.5; }}
  a {{ color: #0969da; }}
  code {{ background: #f3f4f6; padding: 0.1em 0.35em; border-radius: 4px; }}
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
  <p>对应笔记：<code>notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Basis.md</code></p>
</body>
</html>
"""
# Fix double-brace mistake in index — write plain string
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
  <p>对应笔记：<code>notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Basis.md</code></p>
</body>
</html>
"""
(ROOT / "docs" / "index.html").write_text(index, encoding="utf-8")

print("wrote figures:", FIG / plane_name)
print("wrote figures:", FIG / sweep_name)
print("wrote docs:", DOCS)
print("wrote docs/index.html")
