#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Adapt Obsidian-authored Markdown toward GitHub-preview-safe math + links.

Keeps a single in-place source that still opens in Obsidian:
  - ``[[Note]]`` / ``[[Note|text]]`` / ``[[Note#heading]]`` → relative ``[text](Note.md#...)``
  - display ``$$`` fences get blank-line separation GitHub expects
  - inside math, ``\\\\`` row breaks in arrays are normalized; prefer ``\\\\`` (TeX)
  - ``\\imath`` / ``\\jmath`` kept as GitHub MathJax-safe forms under ``\\hat{}``

Usage (from repo root)::

    python tool/obsidian_github_md/adapt_md.py path/to/note.md
    python tool/obsidian_github_md/adapt_md.py --check path/to/note.md
    python tool/obsidian_github_md/adapt_md.py notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/*.md

Exit codes: 0 ok / unchanged under --check; 1 would change under --check; 2 usage error.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# Fenced code / stl / html-embed: leave untouched
FENCE_RE = re.compile(r"(^```[^\n]*\n.*?\n```[ \t]*\r?\n?)", re.MULTILINE | re.DOTALL)

# Obsidian wikilink (not image embeds ![[...]])
WIKI_RE = re.compile(
    r"(?<!!)\[\[([^\]|#]+)(?:#([^\]|]+))?(?:\|([^\]]+))?\]\]"
)

# Display math: $$ ... $$ (non-greedy; allow internal newlines)
DISPLAY_MATH_RE = re.compile(r"(?<!\$)\$\$(.+?)\$\$(?!\$)", re.DOTALL)

# Broken / nonstandard j-hat macros sometimes introduced by editors
BROKEN_J_HAT_RE = re.compile(
    r"\\hat\{\\jmathmath\}|\\hat\{\\mathrm\{j\}\}|\\mathbf\{j\}-hat"
)


def repo_root() -> Path:
    here = Path(__file__).resolve().parent
    for folder in (here, *here.parents):
        if (folder / "assets").is_dir() and (folder / "notebooks").is_dir():
            return folder
    raise FileNotFoundError("run inside Linear_Algebra repo")


def resolve_wiki_target(note_name: str, md_path: Path) -> str | None:
    """Return a relative .md href from md_path's directory, or None if missing."""
    name = note_name.strip()
    if name.endswith(".md"):
        candidates = [name]
    else:
        candidates = [f"{name}.md", name]

    search_dirs = [md_path.parent]
    # also search sibling course folders under notebooks/
    notebooks = repo_root() / "notebooks"
    if notebooks.is_dir():
        search_dirs.extend(p for p in notebooks.rglob("*") if p.is_dir())

    for cand in candidates:
        for base in search_dirs:
            hit = base / cand
            if hit.is_file():
                rel = Path(
                    __import__("os").path.relpath(hit, md_path.parent)
                ).as_posix()
                return rel
    # fall back to same-dir name.md (Obsidian-style); still useful on GitHub
    return candidates[0] if candidates[0].endswith(".md") else f"{candidates[0]}.md"


def convert_wikilinks(text: str, md_path: Path) -> str:
    def repl(m: re.Match[str]) -> str:
        target, heading, alias = m.group(1), m.group(2), m.group(3)
        href = resolve_wiki_target(target, md_path)
        if href is None:
            href = f"{target.strip()}.md"
        if heading:
            # GitHub / Obsidian heading anchors: spaces → -, keep unicode
            anchor = heading.strip().replace(" ", "-")
            href = f"{href}#{anchor}"
        label = (alias or target).strip()
        return f"[{label}]({href})"

    return WIKI_RE.sub(repl, text)


def _fix_matrix_row_breaks(env_body: str) -> str:
    """Repair eaten ``\\`` row breaks without touching ``\\$`` / ``\\,`` / ``\\ ``."""
    s = env_body
    # Only clear row-break mistakes: `2 \ 1` (spaces around a single backslash)
    s = re.sub(r"(?<=\d)\s+\\(?!\\)\s+(?=\d)", r" \\\\ ", s)
    # trailing single `\` before newline → `\\` + newline
    s = re.sub(r"(?<!\\)\\[ \t]*\r?\n", "\\\\\n", s)
    return s


def normalize_math_body(body: str) -> str:
    """Normalize TeX inside a display-math body for GitHub MathJax."""
    s = body.strip("\n")
    s = BROKEN_J_HAT_RE.sub(r"\\hat{\\jmath}", s)
    s = s.replace(r"\hat{\imathmath}", r"\hat{\imath}")
    s = s.replace(r"\hat{\jmathmath}", r"\hat{\jmath}")

    def env_repl(m: re.Match[str]) -> str:
        name, inner = m.group(1), m.group(2)
        return f"\\begin{{{name}}}{_fix_matrix_row_breaks(inner)}\\end{{{name}}}"

    s = re.sub(
        r"\\begin\{(bmatrix|pmatrix|vmatrix|matrix|array|cases)\}(.*?)\\end\{\1\}",
        env_repl,
        s,
        flags=re.DOTALL,
    )
    # Join soft line-wrapped display expressions into one line (GH-friendlier)
    lines = [ln.strip() for ln in s.splitlines() if ln.strip() != ""]
    if len(lines) > 1:
        s = " ".join(lines)
    elif lines:
        s = lines[0]
    return s


def adapt_display_math(text: str) -> str:
    def repl(m: re.Match[str]) -> str:
        body = normalize_math_body(m.group(1))
        return f"$$\n{body}\n$$"

    return DISPLAY_MATH_RE.sub(repl, text)


# Inline $...$ that embeds a multi-row matrix: GitHub Markdown eats `\\` inside
# single-dollar math, leaving `2 \ 1`. Promote those spans to display $$ blocks.
INLINE_MATH_RE = re.compile(r"(?<!\$)\$(?!\$)(.+?)(?<!\$)\$(?!\$)", re.DOTALL)
INLINE_MATRIX_RE = re.compile(
    r"\\begin\{(bmatrix|pmatrix|vmatrix|matrix)\}.*?\\end\{\1\}",
    re.DOTALL,
)


def promote_inline_matrices(text: str) -> str:
    def repl(m: re.Match[str]) -> str:
        body = m.group(1)
        if not INLINE_MATRIX_RE.search(body):
            return m.group(0)
        # Only promote when a TeX row-break is present (or would be after repair)
        if r"\\" not in body and not re.search(r"(?<=\d)\s+\\(?!\\)\s+(?=\d)", body):
            return m.group(0)
        fixed = normalize_math_body(body)
        return f"\n\n$$\n{fixed}\n$$\n\n"

    return INLINE_MATH_RE.sub(repl, text)


def ensure_blank_lines_around_display_math(text: str) -> str:
    """GitHub wants $$ blocks separated from surrounding prose by blank lines."""
    # Operate on newline-split content; rejoin with \n
    raw_lines = text.split("\n")
    out: list[str] = []
    i = 0
    n = len(raw_lines)
    while i < n:
        if raw_lines[i].strip() == "$$":
            if out and out[-1].strip() != "":
                out.append("")
            out.append("$$")
            i += 1
            while i < n:
                out.append(raw_lines[i])
                if raw_lines[i].strip() == "$$":
                    i += 1
                    break
                i += 1
            if i < n and raw_lines[i].strip() != "":
                out.append("")
            continue
        out.append(raw_lines[i])
        i += 1
    return "\n".join(out)


def protect_fences(text: str) -> tuple[str, list[str]]:
    chunks: list[str] = []

    def stash(m: re.Match[str]) -> str:
        chunks.append(m.group(1))
        return f"\0FENCE{len(chunks) - 1}\0"

    return FENCE_RE.sub(stash, text), chunks


def restore_fences(text: str, chunks: list[str]) -> str:
    for i, chunk in enumerate(chunks):
        text = text.replace(f"\0FENCE{i}\0", chunk)
    return text


def adapt_markdown(text: str, md_path: Path) -> str:
    text, fences = protect_fences(text)
    text = convert_wikilinks(text, md_path)
    text = promote_inline_matrices(text)
    text = adapt_display_math(text)
    text = ensure_blank_lines_around_display_math(text)
    # Inline: normalize broken j/i-hat macros outside fences
    text = BROKEN_J_HAT_RE.sub(r"\\hat{\\jmath}", text)
    text = text.replace(r"\hat{\imathmath}", r"\hat{\imath}")
    text = text.replace(r"\hat{\jmathmath}", r"\hat{\jmath}")
    text = restore_fences(text, fences)
    # Normalize EOF newline
    if text and not text.endswith("\n"):
        text += "\n"
    return text


def process_file(path: Path, *, check_only: bool) -> bool:
    """Return True if file would change / did change."""
    original = path.read_text(encoding="utf-8")
    adapted = adapt_markdown(original, path)
    if adapted == original:
        print(f"OK  (unchanged) {path.as_posix()}")
        return False
    if check_only:
        print(f"NEED {path.as_posix()}")
        return True
    path.write_bytes(adapted.replace("\r\n", "\n").encode("utf-8"))
    print(f"FIX {path.as_posix()}")
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "paths",
        nargs="+",
        type=Path,
        help="Markdown files to adapt (globs expanded by the shell)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="report files that need changes; do not write",
    )
    args = parser.parse_args(argv)

    paths: list[Path] = []
    for p in args.paths:
        if p.is_dir():
            paths.extend(sorted(p.rglob("*.md")))
        else:
            paths.append(p)

    if not paths:
        print("no markdown files", file=sys.stderr)
        return 2

    changed = False
    for path in paths:
        if not path.is_file():
            print(f"missing: {path}", file=sys.stderr)
            return 2
        if process_file(path, check_only=args.check):
            changed = True

    if args.check and changed:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
