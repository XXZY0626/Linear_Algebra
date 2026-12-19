# Ch2 figure generators

Maintainer scripts that regenerate Chapter 2 assets under `assets/figures/`.  
**Not** part of the course notebook tree: `notebooks/` on GitHub is `.md` + `.ipynb` only.

## Scripts

| Script | Output |
| --- | --- |
| `_gen_ch02_figures.py` | Static PNGs (`3b1b_ch02_*.png`) |
| `_gen_ch02_stl.py` | ASCII STL → `assets/figures/*.stl` only（粗箭头+XYZ 轴；**不**写入笔记围栏；观感弱于 PNG/Pages） |
| `_gen_ch02_interactive_html.py` | Plotly HTML + `vendor/plotly-*.min.js`（滑条 + 可输入精确数值） |

## Run (from repo root)

```bash
python tool/ch02_figure_generators/_gen_ch02_figures.py
python tool/ch02_figure_generators/_gen_ch02_stl.py
python tool/ch02_figure_generators/_gen_ch02_interactive_html.py
```

Requires packages from the repo `requirements.txt` (numpy / matplotlib; STL/HTML scripts as documented there).
