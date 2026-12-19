"""MkDocs hook: convert Obsidian `html-embed` fences into inline iframes.

In Obsidian, `html-embed` renders interactive Plotly HTML inline via loopback.
On the GitHub Pages site, the exact same fence becomes a responsive <iframe>
so readers get note text, MathJax formulas, and draggable 3D sliders on ONE page.
"""
from __future__ import annotations

import re

EMBED_RE = re.compile(
    r"```html-embed\s*\n(.*?)```",
    re.DOTALL,
)


def _replace_embed(match: re.Match[str]) -> str:
    body = match.group(1)
    file_m = re.search(r"^\s*file:\s*(.+?)\s*$", body, re.MULTILINE)
    height_m = re.search(r"^\s*height:\s*(\d+)\s*$", body, re.MULTILINE)
    if not file_m:
        return match.group(0)

    rel_file = file_m.group(1).strip().replace("\\", "/")
    height = int(height_m.group(1)) if height_m else 720

    # Relative path from any chapter page under notebooks/<course>/ to docs root assets/
    # We mirror assets/figures/ into site_src/assets/figures/
    if rel_file.startswith("assets/"):
        iframe_src = f"../../{rel_file}"
    else:
        iframe_src = rel_file

    return (
        f'<div class="la-3d-embed" style="width:100%;margin:1rem 0;">\n'
        f'  <iframe src="{iframe_src}" width="100%" height="{height}" '
        f'style="border:1px solid #d8dee4;border-radius:8px;background:#fff;" '
        f'loading="lazy" allowfullscreen></iframe>\n'
        f'</div>'
    )


def on_page_markdown(markdown: str, page, config, files) -> str:
    return EMBED_RE.sub(_replace_embed, markdown)
