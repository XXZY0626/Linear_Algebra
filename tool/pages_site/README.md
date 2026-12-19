# GitHub Pages 交互式知识库构建工具

让 **正文、MathJax 公式、可拖拽 Plotly 3D 滑条图** 在同一网页呈现，同时保持 `notebooks/` 下的 Obsidian 笔记为**唯一数据源**（不改动原笔记）。

## 依赖（跨电脑复现）

```bash
pip install mkdocs-material
```

> 本地已安装至 `F:\Python\Python312`（使用 `--no-cache-dir` 避免占用 C 盘缓存）。

## 本地预览

在仓库根目录执行：

```bash
# 构建到 ./site
python tool/pages_site/build_site.py

# 构建并启动本地预览 http://127.0.0.1:8000
python tool/pages_site/build_site.py --serve
```

## 工作原理

- `build_site.py` 将 `notebooks/**/*.md` 与 `assets/figures/` 镜像到临时目录 `.pages_src/`（构建产物不污染原仓库）。
- `hooks.py` 自动将 Obsidian 的 ````html-embed```` 代码块转换为响应式的 `<iframe>`，直接内嵌 `assets/figures/*_interactive.html`（含本地 `vendor/plotly-2.27.0.min.js`，离线也可用）。
- 启用 `pymdownx.arithmatex` + MathJax，并在构建副本中把 GitHub 专用的四反斜杠矩阵换行还原为标准 `\\`。
- 剔除静态网页无意义的 `dataview` 块。

## 自动部署到 GitHub Pages

推送到 `main` 分支后，`.github/workflows/pages.yml` 会自动安装 `mkdocs-material`、运行 `build_site.py` 并发布到 GitHub Pages（在仓库 **Settings → Pages → Build and deployment → Source** 选择 **GitHub Actions** 即可启用）。
