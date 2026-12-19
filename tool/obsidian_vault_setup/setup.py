#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Materialize a shared Obsidian vault config into repo-root ``.obsidian/``.

Clone → run this once → open the repo root as an Obsidian vault → trust plugins.
Reproduces the maintainer's note reading experience (graph patch, HTML Embed
1.0.3 loopback, Dataview, Breadcrumbs, math snippet) without personal
``workspace.json`` / ``graph.json`` session state.

Usage (from repo root or any cwd)::

    python tool/obsidian_vault_setup/setup.py
    python tool/obsidian_vault_setup/setup.py --check
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
VAULT_SRC = HERE / "vault"
PLUGINS_SRC = HERE / "plugins"
APPLY_PY = HERE.parent / "Obsidian全局图谱插件工具" / "apply.py"

# Never overwrite / never ship these (personal session)
SKIP_VAULT_NAMES = frozenset(
    {
        "workspace.json",
        "workspace-mobile.json",
        "graph.json",
        "cache",
    }
)

REQUIRED_PLUGINS = (
    "folders2graph",
    "html-embed",
    "dataview",
    "breadcrumbs",
    "obsidian-hover-editor",
    "in-file-nav-history",
)


def find_repo_root() -> Path:
    for folder in (HERE, *HERE.parents):
        if (folder / "notebooks").is_dir() and (folder / "assets").is_dir():
            return folder
    raise FileNotFoundError("run inside Linear_Algebra repo")


def copy_tree_files(src: Path, dst: Path) -> list[str]:
    """Copy files under src → dst; return relative paths written."""
    written: list[str] = []
    if not src.is_dir():
        return written
    for path in src.rglob("*"):
        if not path.is_file():
            continue
        if path.name in SKIP_VAULT_NAMES or path.name.startswith("data-backup"):
            continue
        rel = path.relative_to(src)
        target = dst / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)
        written.append(rel.as_posix())
    return written


def install(repo: Path) -> int:
    obsidian = repo / ".obsidian"
    obsidian.mkdir(parents=True, exist_ok=True)

    print("==> vault configs")
    for name in copy_tree_files(VAULT_SRC, obsidian):
        print(f"  wrote .obsidian/{name}")

    print("==> community plugins (binaries + settings)")
    for plugin in REQUIRED_PLUGINS:
        src = PLUGINS_SRC / plugin
        if not src.is_dir():
            print(f"  MISSING kit plugin: {plugin}", file=sys.stderr)
            return 2
        dst = obsidian / "plugins" / plugin
        dst.mkdir(parents=True, exist_ok=True)
        # Clear previous plugin files except we overwrite file-by-file
        for name in copy_tree_files(src, dst):
            print(f"  wrote .obsidian/plugins/{plugin}/{name}")

    # folders2graph patched main.js (block.1)
    print("==> Folders to Graph patch (apply.py)")
    if not APPLY_PY.is_file():
        print(f"  missing {APPLY_PY}", file=sys.stderr)
        return 2
    proc = subprocess.run(
        [sys.executable, str(APPLY_PY)],
        cwd=str(APPLY_PY.parent),
        check=False,
    )
    if proc.returncode != 0:
        print("  apply.py failed", file=sys.stderr)
        return proc.returncode

    # Ensure empty nav history (never keep personal cursor trails from a stale copy)
    nav_data = obsidian / "plugins" / "in-file-nav-history" / "data.json"
    nav_data.write_text('{"history":{}}\n', encoding="utf-8")
    print("  reset in-file-nav-history data.json (empty history)")

    print("==> done")
    print("Next (humans and agents):")
    print("  1. Obsidian → Open folder as vault → THIS REPO ROOT")
    print("     (must contain notebooks/, assets/, tool/ — not a course subfolder)")
    print("  2. Trust author + enable community plugins when prompted")
    print("  3. Confirm enabled: folders2graph, html-embed, dataview, breadcrumbs,")
    print("     obsidian-hover-editor, in-file-nav-history")
    print("  4. Do NOT click community Update on Folders to Graph or HTML Embed")
    print("  5. Accept: Ctrl+G red root「线性代数知识库」; Ch2 §6 html-embed draggable")
    print("  Details: tool/obsidian_vault_setup/README.md")
    return 0


def check(repo: Path) -> int:
    """Exit 0 if vault looks set up for shared presentation."""
    obsidian = repo / ".obsidian"
    errors: list[str] = []

    for name in (
        "community-plugins.json",
        "app.json",
        "core-plugins.json",
        "appearance.json",
        "snippets/fix-mathjax-operators.css",
    ):
        if not (obsidian / name).is_file():
            errors.append(f"missing .obsidian/{name}")

    try:
        enabled = json.loads(
            (obsidian / "community-plugins.json").read_text(encoding="utf-8")
        )
    except OSError:
        enabled = []
    for plugin in REQUIRED_PLUGINS:
        if plugin not in enabled:
            errors.append(f"community-plugins.json missing {plugin}")
        main = obsidian / "plugins" / plugin / "main.js"
        manifest = obsidian / "plugins" / plugin / "manifest.json"
        if not main.is_file():
            errors.append(f"missing plugin main.js: {plugin}")
        if not manifest.is_file():
            errors.append(f"missing plugin manifest: {plugin}")

    f2g_data = obsidian / "plugins" / "folders2graph" / "data.json"
    if f2g_data.is_file():
        data = json.loads(f2g_data.read_text(encoding="utf-8"))
        if data.get("rootNodeLabel") != "线性代数知识库":
            errors.append("folders2graph data.json rootNodeLabel mismatch")
    else:
        errors.append("missing folders2graph/data.json")

    html_manifest = obsidian / "plugins" / "html-embed" / "manifest.json"
    if html_manifest.is_file():
        ver = json.loads(html_manifest.read_text(encoding="utf-8")).get("version")
        if ver != "1.0.3":
            errors.append(f"html-embed version {ver!r} (want 1.0.3 loopback)")
    else:
        errors.append("missing html-embed manifest")

    # Patch consistency
    if APPLY_PY.is_file():
        proc = subprocess.run(
            [sys.executable, str(APPLY_PY), "--check"],
            cwd=str(APPLY_PY.parent),
            check=False,
        )
        if proc.returncode != 0:
            errors.append("folders2graph main.js does not match apply.py --check")

    if errors:
        print("CHECK FAIL:")
        for e in errors:
            print(f"  - {e}")
        print("Run: python tool/obsidian_vault_setup/setup.py")
        return 1
    print("CHECK OK: Obsidian vault setup matches shared kit")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify .obsidian matches the shared kit (no writes)",
    )
    args = parser.parse_args(argv)
    repo = find_repo_root()
    if args.check:
        return check(repo)
    return install(repo)


if __name__ == "__main__":
    raise SystemExit(main())
