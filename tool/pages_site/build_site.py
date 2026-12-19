"""Build the Linear Algebra interactive GitHub Pages site with MkDocs Material.

Usage (from repository root):
    python tool/pages_site/build_site.py          # build into ./site
    python tool/pages_site/build_site.py --serve  # build & preview on http://127.0.0.1:8000

Single source of truth:
  - Reads notes directly from `notebooks/`
  - Mirrors `assets/figures/` (PNG, GIF, interactive HTML + vendor Plotly.js)
  - Converts Obsidian `html-embed` code fences into inline <iframe> via hooks.py
  - Leaves original Obsidian notes untouched!
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STAGING = ROOT / ".pages_src"
SITE_OUT = ROOT / "site"
MKDOCS_YML = ROOT / "tool" / "pages_site" / "mkdocs.yml"
NOTEBOOKS = ROOT / "notebooks"
FIGURES = ROOT / "assets" / "figures"

# Optional: fix Markdown relative image paths & 4-backslash matrix breaks for MathJax in MkDocs
MATH_CONFIG_JS = """window.MathJax = {
  tex: {
    inlineMath: [["\\\\(", "\\\\)"], ["$", "$"]],
    displayMath: [["\\\\[", "\\\\]"], ["$$", "$$"]],
    processEscapes: true,
    processEnvironments: true
  },
  options: {
    ignoreHtmlClass: ".*|",
    processHtmlClass: "arithmatex"
  }
};
"""


def _normalize_md_for_mkdocs(text: str) -> str:
    """Adapt GitHub 4-backslash matrix EOLs back to standard MathJax `\\\\` for MkDocs.

    In GitHub's CommonMark pass, 4 backslashes (`\\\\\\\\`) are collapsed to 2 (`\\\\`).
    MkDocs + pymdownx.arithmatex preserves backslashes inside math, so we normalize
    `\\\\\\\\` -> `\\\\` inside math blocks only when building the web copy.
    """
    def fix_math(m: re.Match[str]) -> str:
        return m.group(0).replace("\\\\\\\\", "\\\\")

    text = re.sub(r"\$\$(.*?)\$\$", fix_math, text, flags=re.DOTALL)
    # Remove Obsidian dataview blocks that aren't meaningful on static HTML
    text = re.sub(r"## 谁引用了本页\s*\n+```dataview.*?```", "", text, flags=re.DOTALL)
    return text


def prepare_staging() -> None:
    if STAGING.exists():
        shutil.rmtree(STAGING)
    STAGING.mkdir(parents=True, exist_ok=True)

    # 1. Landing page from README or concise index
    index_md = STAGING / "index.md"
    index_md.write_text(
        """# Linear Algebra · 线性代数交互知识库

欢迎来到 **Linear Algebra** 在线交互版（由 `notebooks/` 自动构建，与本地 Obsidian 笔记同源）。

- **正文、数学公式、可拖拽 3D 交互图（含标量滑条）同页呈现**，无需来回跳转。

## 推荐阅读入口

- [Linear Combinations, Span, and Basis（含 3D 交互图）](notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Basis.md)
- [Vectors（向量）](notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Vectors.md)
- [3Blue1Brown《线性代数的本质》总览](notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/README.md)
- [线性代数目录](notebooks/线性代数目录.md)
""",
        encoding="utf-8",
    )

    # 2. Copy notebooks/**/*.md (normalized for MkDocs MathJax)
    for src in NOTEBOOKS.rglob("*.md"):
        rel = src.relative_to(ROOT)
        dst = STAGING / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        content = src.read_text(encoding="utf-8")
        dst.write_text(_normalize_md_for_mkdocs(content), encoding="utf-8")

    # 3. Copy assets/figures/ (PNG, GIF, interactive HTML, vendor/plotly)
    if FIGURES.exists():
        shutil.copytree(FIGURES, STAGING / "assets" / "figures")

    # 4. Write MathJax config JS
    js_dir = STAGING / "javascripts"
    js_dir.mkdir(parents=True, exist_ok=True)
    (js_dir / "mathjax.js").write_text(MATH_CONFIG_JS, encoding="utf-8")

    print(f"staging ready: {STAGING}")


def run_mkdocs(serve: bool = False, port: int = 8000) -> int:
    cmd = [sys.executable, "-m", "mkdocs"]
    if serve:
        cmd += ["serve", "-f", str(MKDOCS_YML), "-a", f"127.0.0.1:{port}"]
    else:
        cmd += ["build", "-f", str(MKDOCS_YML), "-d", str(SITE_OUT), "--clean"]
    print("running:", " ".join(cmd))
    return subprocess.call(cmd, cwd=str(ROOT))


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Linear Algebra interactive Pages site")
    parser.add_argument("--serve", action="store_true", help="Start local preview server")
    parser.add_argument("--port", type=int, default=8000, help="Preview server port")
    args = parser.parse_args()

    prepare_staging()
    return run_mkdocs(serve=args.serve, port=args.port)


if __name__ == "__main__":
    raise SystemExit(main())
