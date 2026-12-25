# GitHub Pages 交互式知识库构建工具

日常改笔记、导航、发布与踩坑记录 → **[`MAINTENANCE.md`](MAINTENANCE.md)**（维护准则；当前工具版 **`pages_site 1.1.0`**，与 `build_site.py` 的 `VERSION` 同步）。

本文件说明**构建依赖与原理**：让正文、MathJax 公式、可拖拽 Plotly 3D 滑条在同一网页呈现，同时保持 `notebooks/` 下 Obsidian 笔记为**唯一数据源**（构建不改动原笔记）。

## 依赖

```bash
pip install mkdocs-material
```

## 本地预览

在仓库根目录：

```bash
# 构建到 ./site
python tool/pages_site/build_site.py

# 构建并启动本地预览（默认 http://127.0.0.1:8000）
python tool/pages_site/build_site.py --serve
```

## 工作原理

- `build_site.py` 将 `notebooks/**/*.md` 与 `assets/figures/` 镜像到临时目录 `.pages_src/`（构建产物不污染源笔记）。
- 站点**不发布** `.ipynb`：构建副本里把相对路径的 `[…](*.ipynb)` 改写成 GitHub `blob/main/…` 链接，避免 github.io 上点进 `.ipynb` 出现 404；Obsidian / 仓库内源文件仍用相对路径。
- `hooks.py` 将 Obsidian 的 `html-embed` 代码块转为响应式 `<iframe>`，内嵌 `assets/figures/*_interactive.html`（含本地 `vendor/plotly-*.min.js`，可离线）。
- 启用 `pymdownx.arithmatex` + MathJax；在构建副本中把 GitHub 专用的四反斜杠矩阵换行还原为标准 `\\`。
- MathJax 配置写入 staging 的 `javascripts/mathjax.js`：含 `document$.subscribe` 重排版，避免 `navigation.instant` / 点标题 ¶ 后公式露出 `\(...\)` 原文（见 MAINTENANCE 1.1.0）。
- 剔除静态站无意义的 `dataview` 块。

## 自动部署

推送到 `main` 后，[`.github/workflows/pages.yml`](../../.github/workflows/pages.yml) 安装 `mkdocs-material`、运行 `build_site.py`，并将 `./site` 发布到 GitHub Pages。仓库 **Settings → Pages → Source** 选 **GitHub Actions**（推荐）。备选 `/docs` 手同步见 [`MAINTENANCE.md`](MAINTENANCE.md) §3。
