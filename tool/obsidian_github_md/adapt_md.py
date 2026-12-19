#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Adapt Obsidian-authored Markdown toward GitHub-preview-safe math + links.

Keeps a single in-place source that still opens in Obsidian:
  - ``[[Note]]`` / ``[[Note|text]]`` / ``[[Note#heading]]`` → relative ``[text](Note.md#...)``
  - display ``$$`` fences get blank-line separation GitHub expects
  - inside matrix/array envs, each row on its own line with ``\\\\\\\\`` at EOL in the
    file (CommonMark eats one ``\\\\`` level; MathJax must still see ``\\\\``)
  - digit subscripts ``_{1}`` / ``_1`` → Unicode ``₁`` (GFM emphasis would otherwise
    break ``$\\vec{v}_{1}$`` into a raw leak)
  - set braces ``\\{`` / ``\\lbrace`` → fullwidth ``｛｝``, then **move braces outside**
    inline ``$...$`` with spaces (``$｛a,b｝$`` → ``｛ $a$, $b$ ｝``; glued ``｛$`` breaks GFM)
  - neutralize spacing macros CommonMark turns into punctuation: ``\\,`` ``\\;`` ``\\!`` ``\\:``
    (else GitHub shows literal commas between scalar and vector)
  - currency ``\\$123`` inside math → fullwidth ``＄123`` (raw ``$`` re-opens GFM math)
  - ``\\hat{\\imath}`` / ``\\hat{\\jmath}`` → ``\\hat{\\mathrm{i}}`` / ``\\hat{\\mathrm{j}}``
    (GitHub MathJax often leaves raw ``$\\hat{\\jmath}$`` otherwise)
  - keep ``\\textcolor{c}{...}`` / ``\\color`` (GitHub MathJax loads color; do not strip)
  - mid-sentence simple 2-row ``bmatrix``/``pmatrix`` → ``\\left[a\\atop b\\right]``
    (GFM inline MathJax often skips array envs; ``\\atop`` stays in plain ``$...$``)
  - mid-sentence complex matrices → soft-promote to display ``$$`` (prose before/after kept)
  - adjacent ``$a$、$b$`` (Chinese顿号) → single ``$a, b$`` to avoid half-rendered spans
  - strip spaces next to ``$`` / ``$$`` delimiters (GFM: no space after open / before close)
  - ``$x$ 乘 $\\vec{v}$`` → ``$x\\vec{v}$``; pad space after CJK quotes /顿号/分号 before ``$``
  - relation ``<`` / ``>`` inside math → ``\\lt`` / ``\\gt`` (GFM HTML eats bare ``<``)

Usage (from repo root)::

    python tool/obsidian_github_md/adapt_md.py path/to/note.md
    python tool/obsidian_github_md/adapt_md.py --check path/to/note.md
    python tool/obsidian_github_md/adapt_md.py --self-test
    python tool/obsidian_github_md/adapt_md.py notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/*.md

Exit codes: 0 ok / unchanged under --check; 1 would change under --check; 2 usage error.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# Bump when shipping a verified adapter release (see README「修改历史」).
VERSION = "1.0.4"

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
    r"\\hat\{\\jmathmath\}|\\mathbf\{j\}-hat"
)

# GitHub MathJax: \imath/\jmath often unknown → raw leak of $\hat{\jmath}$
HAT_IMATH_RE = re.compile(r"\\hat\{\\imath\}")
HAT_JMATH_RE = re.compile(r"\\hat\{\\jmath\}")

# Adjacent inline math split by Chinese顿号 (optional spaces): $a$、$b$ / $a$ 、 $b$
ADJACENT_INLINE_DUNHAO_RE = re.compile(
    r"(?<!\$)\$(?!\$)([^$\n]{1,80})\$(?!\$)\s*、\s*(?<!\$)\$(?!\$)([^$\n]{1,80})\$(?!\$)"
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


# CommonMark ASCII-punctuation unescape turns these into literal punctuation
# (e.g. ``\,`` → ``,`` → ``3,\hat{i}``). Strip them; juxtaposition is fine.
EATEN_SPACING_RE = re.compile(r"\\[,;:!>]")


def neutralize_eaten_spacing(s: str) -> str:
    """Remove thin/med/neg spacing macros that GitHub Markdown eats into punctuation.

    Also turn TeX control-space ``\\ `` into a normal space (keeps ``a, b`` readable
    without a leftover backslash in the CommonMark pass).
    """
    s = EATEN_SPACING_RE.sub("", s)
    # TeX control-space ``\ `` → normal space. Do NOT touch ``\\ `` (matrix row break).
    s = re.sub(r"(?<!\\)\\ ", " ", s)
    return s


def neutralize_currency_dollars(s: str) -> str:
    """``\\$300`` → ``＄300`` so GFM does not treat the dollar as a math delimiter."""
    return re.sub(r"\\\$(?=\d)", "＄", s)


def neutralize_eaten_braces(s: str) -> str:
    """Rewrite set braces to fullwidth Unicode ``｛｝`` (GFM-safe).

    CommonMark eats ``\\{`` / ``\\}``. Named ``\\lbrace`` / ``\\rbrace`` still
    often fail inline on github.com when the same span also has subscripts.
    Fullwidth ``｛｝`` render as braces in both Obsidian and GitHub MathJax and
    need no backslash.
    """
    s = s.replace(r"\lbrace", "｛")
    s = s.replace(r"\rbrace", "｝")
    # literal \{ \} only (not \begin{...} / \frac{...} / \vec{...})
    s = re.sub(r"(?<!\\)\\\{", "｛", s)
    s = re.sub(r"(?<!\\)\\\}", "｝", s)
    # drop padding that used to sit after \lbrace / before \rbrace
    s = re.sub(r"｛[ \t]+", "｛", s)
    s = re.sub(r"[ \t]+｝", "｝", s)
    return s


# Digit subscripts: GFM treats `_` as emphasis and turns ``\vec{v}_{1}`` into
# ``\vec{v} {1}``, which breaks the whole inline `$...$` span (raw leak).
_SUB_TRANS = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def to_unicode_subscripts(s: str) -> str:
    """``_{12}`` / ``_1`` → Unicode subscripts（Obsidian + GitHub 都稳）."""
    s = re.sub(
        r"_\{([0-9]+)\}",
        lambda m: m.group(1).translate(_SUB_TRANS),
        s,
    )
    s = re.sub(
        r"(?<![\\A-Za-z])_([0-9])(?![0-9{])",
        lambda m: m.group(1).translate(_SUB_TRANS),
        s,
    )
    return s


def trim_math_delimiter_padding(text: str) -> str:
    """GFM/pandoc: opening ``$`` must not be followed by space; closing must not
    be preceded by space. Also trim inside ``$$`` bodies' first/last line edges.
    """

    def inline_repl(m: re.Match[str]) -> str:
        body = m.group(1).strip()
        if not body:
            return m.group(0)
        return f"${body}$"

    text = INLINE_MATH_LINE_RE.sub(inline_repl, text)

    def display_repl(m: re.Match[str]) -> str:
        body = m.group(1).strip("\n")
        # keep internal newlines; strip only edge blank lines / edge spaces on first/last
        lines = body.split("\n")
        while lines and lines[0].strip() == "":
            lines.pop(0)
        while lines and lines[-1].strip() == "":
            lines.pop()
        if not lines:
            return m.group(0)
        lines[0] = lines[0].lstrip()
        lines[-1] = lines[-1].rstrip()
        return "$$\n" + "\n".join(lines) + "\n$$"

    return DISPLAY_MATH_RE.sub(display_repl, text)


# 「$x$ 乘 $\vec{v}_1$」→「$x\vec{v}_1$」(one span; avoids failed single-letter $x$)
# Second span may include subscripts: \vec{v}_1 / \vec{v}_{12}
SCALAR_TIMES_VEC_RE = re.compile(
    r"(?<!\$)\$(?!\$)([A-Za-z])\$(?!\$)"
    r"\s*乘\s*"
    r"(?<!\$)\$(?!\$)(\\vec\{[^}]+\}(?:_(?:\{[^}]+\}|[A-Za-z0-9]+))?)\$(?!\$)"
)


def rewrite_scalar_times_vec(text: str) -> str:
    prev = None
    while prev != text:
        prev = text
        text = SCALAR_TIMES_VEC_RE.sub(r"$\1\2$", text)
    return text


# CJK opening quotes/brackets glued to `$` break GFM math (markup#1742);
# fullwidth set braces ｛｝ same class — ``｛$`` leaves the first span raw-leaked.
# 顿号/分号等 likewise: ``、$y$`` / ``;$c`` → second span raw-leaks.
CJK_OPEN_BEFORE_DOLLAR_RE = re.compile(r"([「『（【《｛、；。：！？，])(\$(?!\$))")
ASCII_PUNCT_BEFORE_DOLLAR_RE = re.compile(r"([;,.])(\$(?!\$))")
# closing `$` glued to CJK close quote / fullwidth brace
DOLLAR_BEFORE_CJK_CLOSE_RE = re.compile(r"(\$(?!\$))([」』）】》｝])")


def pad_cjk_before_inline_math(text: str) -> str:
    text = CJK_OPEN_BEFORE_DOLLAR_RE.sub(r"\1 \2", text)
    text = ASCII_PUNCT_BEFORE_DOLLAR_RE.sub(r"\1 \2", text)
    text = DOLLAR_BEFORE_CJK_CLOSE_RE.sub(r"\1 \2", text)
    return text


def neutralize_relation_ops(s: str) -> str:
    """Bare ``<`` / ``>`` inside math → ``\\lt`` / ``\\gt`` (GFM HTML)."""
    s = re.sub(r"(?<!\\)<(?!=)", r"\\lt ", s)
    s = re.sub(r"(?<!\\)>(?!=)", r"\\gt ", s)
    # collapse accidental double spaces around the macros
    s = re.sub(r"\\lt\s+", r"\\lt ", s)
    s = re.sub(r"\\gt\s+", r"\\gt ", s)
    return s


def _mark_tex_row_breaks(s: str) -> str:
    """Mark matrix row breaks with ``\\0ROW\\0`` (shared by display + inline fixers).

    Careful with ``\\\\1`` (already four file backslashes before a digit): a naive
    ``(\\+)(?![\\w@])`` backtracks and leaves a stray ``\\`` → ``\\\\\\\\\\1``.
    Digits are not TeX control words — consume the whole run. For ``\\\\\\frac``,
    keep the final ``\\`` for the command.
    """
    s = re.sub(r"[ \t]*\\cr[ \t]*", "\0ROW\0", s)
    # Repair eaten single-backslash mistakes: `2 \ 1`
    s = re.sub(r"(?<=\d)\s+\\(?!\\)\s+(?=\d)", "\0ROW\0", s)
    # Lone backslash before newline → row break
    s = re.sub(r"(?<!\\)\\[ \t]*\r?\n", "\0ROW\0", s)

    def slash_run(m: re.Match[str]) -> str:
        n = len(m.group(1))
        if n < 2:
            return m.group(0)
        after = m.string[m.end() : m.end() + 1]
        if after.isalpha() or after == "@":
            # ``\\\frac`` → row break + ``\frac``; bare ``\\frac`` leave alone
            if n >= 3:
                return "\0ROW\0\\"
            return m.group(0)
        return "\0ROW\0"

    return re.sub(r"[ \t]*(\\+)[ \t]*", slash_run, s)


def _fix_matrix_row_breaks(env_body: str) -> str:
    """Repair matrix rows for GitHub: ``\\\\\\\\`` at EOL (never mid-line).

    CommonMark hard-breaks consume a trailing ``\\\\``, so a file that only has
    two backslashes leaves MathJax with no row break → horizontal ``[ 3 -2 ]``.
    Write four backslashes at EOL so MathJax still sees ``\\\\``. Mid-line
    ``\\cr`` is unreliable on github.com — do not use it.
    """
    s = _mark_tex_row_breaks(env_body)
    if "\0ROW\0" not in s:
        return s if s.startswith("\n") else f"\n{s.strip()}\n"
    parts = [p.strip() for p in s.split("\0ROW\0") if p.strip()]
    if len(parts) <= 1:
        return s if s.startswith("\n") else f"\n{s.strip()}\n"
    # Four backslashes in the returned string → four in the .md file.
    return "\n" + "\\\\\\\\\n".join(parts) + "\n"


def _fix_matrix_row_breaks_inline(env_body: str) -> str:
    """Same row-break repair as display, but keep one physical line for mid-prose ``$...$``."""
    s = _mark_tex_row_breaks(env_body)
    if "\0ROW\0" not in s:
        return s.strip()
    parts = [p.strip() for p in s.split("\0ROW\0") if p.strip()]
    if len(parts) <= 1:
        return s.strip()
    # Four backslashes, no newlines — stays inside a single-line ``$...$``.
    return "\\\\\\\\".join(parts)


def _harden_matrix_envs_inline(body: str) -> str:
    """Apply inline four-backslash row breaks inside matrix envs in a math body."""

    def env_repl(m: re.Match[str]) -> str:
        name, inner = m.group(1), m.group(2)
        return (
            f"\\begin{{{name}}}{_fix_matrix_row_breaks_inline(inner)}\\end{{{name}}}"
        )

    return re.sub(
        r"\\begin\{(bmatrix|pmatrix|vmatrix|matrix)\}(.*?)\\end\{\1\}",
        env_repl,
        body,
        flags=re.DOTALL,
    )


def _matrix_row_parts(inner: str) -> list[str]:
    """Split a matrix env body into row strings (row-break aware)."""
    s = _mark_tex_row_breaks(inner)
    if "\0ROW\0" not in s:
        return [s.strip()] if s.strip() else []
    return [p.strip() for p in s.split("\0ROW\0") if p.strip()]


def _is_simple_two_row_column(name: str, inner: str) -> bool:
    """True for a plain 2×1 ``bmatrix``/``pmatrix`` (safe to rewrite with ``\\atop``)."""
    if name not in ("bmatrix", "pmatrix"):
        return False
    if r"\begin{" in inner:
        return False
    if r"\textcolor" in inner or r"\color" in inner:
        return False
    parts = _matrix_row_parts(inner)
    if len(parts) != 2:
        return False
    if any("&" in p for p in parts):
        return False
    return True


def _column_to_atop(name: str, inner: str) -> str:
    """``\\begin{bmatrix}a\\\\b\\end{bmatrix}`` → ``\\left[a\\atop b\\right]``."""
    parts = _matrix_row_parts(inner)
    a, b = parts[0], parts[1]
    if name == "pmatrix":
        return f"\\left({a}\\atop {b}\\right)"
    return f"\\left[{a}\\atop {b}\\right]"


def _rewrite_simple_column_matrices(body: str) -> tuple[str, bool]:
    """Rewrite simple 2-row columns to ``\\atop``.

    Returns ``(new_body, has_complex_matrix_left)``.
    """
    complex_left = False

    def env_repl(m: re.Match[str]) -> str:
        nonlocal complex_left
        name, inner = m.group(1), m.group(2)
        if _is_simple_two_row_column(name, inner):
            return _column_to_atop(name, inner)
        complex_left = True
        return m.group(0)

    new = re.sub(
        r"\\begin\{(bmatrix|pmatrix|vmatrix|matrix)\}(.*?)\\end\{\1\}",
        env_repl,
        body,
        flags=re.DOTALL,
    )
    return new, complex_left


def _inline_matrix_needs_row_fix(body: str) -> bool:
    if not INLINE_MATRIX_RE.search(body):
        return False
    return bool(
        r"\\" in body
        or re.search(r"(?<=\d)\s+\\(?!\\)\s+(?=\d)", body)
    )


def normalize_hat_macros(s: str) -> str:
    """Map ı/ȷ hats to GitHub-safe ``\\hat{\\mathrm{i|j}}``."""
    s = BROKEN_J_HAT_RE.sub(r"\\hat{\\mathrm{j}}", s)
    s = s.replace(r"\hat{\imathmath}", r"\hat{\mathrm{i}}")
    s = s.replace(r"\hat{\jmathmath}", r"\hat{\mathrm{j}}")
    s = HAT_IMATH_RE.sub(r"\\hat{\\mathrm{i}}", s)
    s = HAT_JMATH_RE.sub(r"\\hat{\\mathrm{j}}", s)
    return s


def join_adjacent_inline_dunhao(text: str) -> str:
    """Merge ``$…$、$…$`` into ``$…,\\ …$``.

    GFM often fails the span **after** Chinese顿号 ``、`` (same class of bugs as
    markup#1742). Merge any two moderate inline spans separated only by顿号.
    """

    def repl(m: re.Match[str]) -> str:
        left, right = m.group(1).strip(), m.group(2).strip()
        if not left or not right or len(left) > 100 or len(right) > 100:
            return m.group(0)
        # Prefer plain ", " — do not emit \, (CommonMark turns it into a comma)
        return f"${left}, {right}$"

    prev = None
    while prev != text:
        prev = text
        text = ADJACENT_INLINE_DUNHAO_RE.sub(repl, text)
    return text


def normalize_math_body(body: str) -> str:
    """Normalize TeX inside a display-math body for GitHub MathJax.

    Keeps ``\\textcolor`` / ``\\color`` (GitHub MathJax color extension).
    """
    s = body.strip("\n")
    s = normalize_hat_macros(s)
    s = neutralize_eaten_spacing(s)
    s = neutralize_currency_dollars(s)
    s = neutralize_relation_ops(s)
    s = neutralize_eaten_braces(s)
    s = to_unicode_subscripts(s)

    def env_repl(m: re.Match[str]) -> str:
        name, inner = m.group(1), m.group(2)
        return f"\\begin{{{name}}}{_fix_matrix_row_breaks(inner)}\\end{{{name}}}"

    s = re.sub(
        r"\\begin\{(bmatrix|pmatrix|vmatrix|matrix|array|cases)\}(.*?)\\end\{\1\}",
        env_repl,
        s,
        flags=re.DOTALL,
    )
    # Do NOT collapse matrix/cases bodies to one line (row breaks need EOLs).
    if re.search(r"\\begin\{(bmatrix|pmatrix|vmatrix|matrix|array|cases)\}", s):
        return s.strip("\n")
    # Non-matrix display: join soft-wrapped prose lines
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


# Single-line inline $...$ only (never cross newlines — avoids eating prose).
INLINE_MATH_LINE_RE = re.compile(r"(?<!\$)\$(?!\$)([^$\n]+)\$(?!\$)")
INLINE_MATRIX_RE = re.compile(
    r"\\begin\{(bmatrix|pmatrix|vmatrix|matrix)\}.*?\\end\{\1\}",
    re.DOTALL,
)


def adapt_inline_math(text: str) -> str:
    """Normalize TeX inside single-line ``$...$`` (hats / spacing; keep textcolor)."""

    def repl(m: re.Match[str]) -> str:
        body = m.group(1)
        fixed = to_unicode_subscripts(
            neutralize_eaten_braces(
                neutralize_relation_ops(
                    neutralize_currency_dollars(
                        neutralize_eaten_spacing(
                            normalize_hat_macros(body)
                        )
                    )
                )
            )
        ).strip()
        if not fixed:
            return m.group(0)
        return f"${fixed}$"

    return INLINE_MATH_LINE_RE.sub(repl, text)


def _split_top_level_commas(s: str) -> list[str]:
    """Split on commas not inside ``{...}`` / ``｛...｝``."""
    parts: list[str] = []
    buf: list[str] = []
    depth_ascii = 0
    depth_fw = 0
    i = 0
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s):
            buf.append(ch)
            buf.append(s[i + 1])
            i += 2
            continue
        if ch == "{":
            depth_ascii += 1
            buf.append(ch)
        elif ch == "}":
            depth_ascii = max(0, depth_ascii - 1)
            buf.append(ch)
        elif ch == "｛":
            depth_fw += 1
            buf.append(ch)
        elif ch == "｝":
            depth_fw = max(0, depth_fw - 1)
            buf.append(ch)
        elif ch == "," and depth_ascii == 0 and depth_fw == 0:
            parts.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
        i += 1
    tail = "".join(buf).strip()
    if tail:
        parts.append(tail)
    return parts


def _format_fw_set_outside_math(inner: str) -> str:
    """Emit set with spaces so ``｛$`` / ``$｝`` never glue (GFM markup#1742)."""
    parts = [p for p in _split_top_level_commas(inner) if p]
    if not parts:
        return "｛｝"
    if len(parts) == 1:
        return f"｛ ${parts[0]}$ ｝"
    return "｛ " + ", ".join(f"${p}$" for p in parts) + " ｝"


def extract_fullwidth_braces_from_inline_math(text: str) -> str:
    """Move fullwidth set braces out of inline ``$...$``.

    GFM/MathJax often raw-leaks ``$｛\\\\vec{v}₁,\\\\vec{v}₂｝$`` as a whole.
    Safe forms (spaces required — glued ``｛$`` breaks the first span)::

        $｛a,b｝$           → ｛ $a$, $b$ ｝
        $\\mathrm{span}｛v,w｝$ → $\\mathrm{span}$｛ $v$, $w$ ｝
    """

    def repl(m: re.Match[str]) -> str:
        body = m.group(1)
        # Entire span is a set: $｛...｝$
        if body.startswith("｛") and body.endswith("｝") and body.count("｛") == 1:
            return _format_fw_set_outside_math(body[1:-1])

        # Embedded sets: prefix｛inner｝suffix (possibly multiple)
        if "｛" not in body:
            return m.group(0)

        out: list[str] = []
        last = 0
        for bm in re.finditer(r"｛([^｛｝]*)｝", body):
            before = body[last : bm.start()]
            if before:
                out.append(f"${before}$")
            out.append(_format_fw_set_outside_math(bm.group(1)))
            last = bm.end()
        after = body[last:]
        if after:
            out.append(f"${after}$")
        return "".join(out) if out else m.group(0)

    return INLINE_MATH_LINE_RE.sub(repl, text)


def _adapt_mid_sentence_matrix_line(line: str) -> list[str]:
    """Mid-sentence matrices: simple 2-row → ``\\atop``; complex → soft ``$$``.

    May return multiple lines when a complex matrix is soft-promoted.
    """
    if not INLINE_MATRIX_RE.search(line):
        return [line]

    result: list[str] = []
    buf: list[str] = []
    last = 0
    soft_promoted = False

    for mm in INLINE_MATH_LINE_RE.finditer(line):
        body = mm.group(1)
        if not INLINE_MATRIX_RE.search(body):
            continue

        buf.append(line[last : mm.start()])
        last = mm.end()

        rewritten, complex_left = _rewrite_simple_column_matrices(body)
        if not complex_left and not INLINE_MATRIX_RE.search(rewritten):
            buf.append(f"${rewritten}$")
            continue

        # Soft-promote remaining / complex matrix to display math.
        before = "".join(buf).rstrip()
        buf = []
        soft_promoted = True
        if before:
            result.append(before)
        display_body = normalize_math_body(rewritten)
        result.extend(["", "$$", display_body, "$$", ""])

    tail = line[last:]
    if soft_promoted:
        after = tail.lstrip()
        if after:
            result.append(after)
        # Drop leading/trailing empties introduced only by join noise; keep $$ blanks.
        while result and result[0] == "":
            result.pop(0)
        while result and result[-1] == "":
            result.pop()
        return result if result else [""]

    buf.append(tail)
    return ["".join(buf)]


def promote_inline_matrices(text: str) -> str:
    """Whole-line inline matrices → ``$$``; mid-sentence → ``\\atop`` or soft ``$$``.

    - Line is only ``$...bmatrix...$`` → promote to display (upright + blank lines).
    - Mid-sentence simple 2×1 ``bmatrix``/``pmatrix`` → ``\\left[a\\atop b\\right]``
      (GFM inline MathJax often ignores array envs; ``\\atop`` works in plain ``$``).
    - Mid-sentence complex matrices → soft-promote to ``$$``; prose before/after kept.
    """
    out_lines: list[str] = []
    for line in text.split("\n"):
        m = re.fullmatch(r"(\s*)(\$(?!\$)([^$\n]+)\$(?!\$))(\s*)", line)
        if m and _inline_matrix_needs_row_fix(m.group(3)):
            fixed = normalize_math_body(m.group(3))
            out_lines.extend(["", "$$", fixed, "$$", ""])
            continue

        out_lines.extend(_adapt_mid_sentence_matrix_line(line))
    return "\n".join(out_lines)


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
    text = rewrite_scalar_times_vec(text)
    text = pad_cjk_before_inline_math(text)
    text = promote_inline_matrices(text)
    text = adapt_display_math(text)
    text = adapt_inline_math(text)
    # After braces→fullwidth inside math, pull ｛｝ outside $...$
    text = extract_fullwidth_braces_from_inline_math(text)
    # Pad ｛$ / $｝ created above (pad ran earlier, before extract)
    text = pad_cjk_before_inline_math(text)
    text = join_adjacent_inline_dunhao(text)
    text = trim_math_delimiter_padding(text)
    text = ensure_blank_lines_around_display_math(text)
    # Catch any remaining hat / spacing outside recognized math spans
    text = normalize_hat_macros(text)
    text = neutralize_eaten_spacing(text)
    text = neutralize_currency_dollars(text)
    # Do NOT run neutralize_relation_ops on whole doc — would mangle HTML/blockquotes.
    text = neutralize_eaten_braces(text)
    text = to_unicode_subscripts(text)
    # Keep \\textcolor (do not strip)
    # Newly created $...$ from brace extraction need the same inline hygiene
    text = adapt_inline_math(text)
    text = extract_fullwidth_braces_from_inline_math(text)
    text = pad_cjk_before_inline_math(text)
    # braces may reintroduce padding; trim again
    text = trim_math_delimiter_padding(text)
    text = restore_fences(text, fences)
    # Normalize EOF newline
    if text and not text.endswith("\n"):
        text += "\n"
    return text


def self_test() -> None:
    """Quick regressions for CommonMark-eaten math (no network)."""
    root = repo_root()
    dummy = root / "notebooks" / "_adapt_self_test.md"

    # Fig1/Fig3: thin space must not survive as \,
    spaced = adapt_markdown(
        "$$a\\,\\vec{v} + b\\,\\vec{w}.$$\n\n$3\\,\\hat{\\mathrm{i}}$\n",
        dummy,
    )
    assert r"\," not in spaced, spaced
    assert r"a\vec{v}" in spaced and r"b\vec{w}" in spaced, spaced
    assert r"3\hat{\mathrm{i}}" in spaced, spaced

    # Fig2: one-line matrix → multiline with \\\\ at EOL (four backslashes in file)
    matrix = adapt_markdown(
        "$$\n\\begin{bmatrix} 3 \\\\ -2 \\end{bmatrix}\n$$\n",
        dummy,
    )
    body = matrix.split("$$")[1]
    assert "3" in body and "-2" in body, matrix
    # each row on its own physical line with four backslashes at EOL
    assert re.search(r"3\s*\\\\\\\\\n\s*-2", body), matrix
    # idempotent
    matrix2 = adapt_markdown(matrix, dummy)
    assert re.search(r"3\s*\\\\\\\\\n\s*-2", matrix2.split("$$")[1]), matrix2

    fracs = adapt_markdown(
        "$$\\begin{bmatrix} \\frac{1}{2} \\\\ \\frac{5}{2} \\end{bmatrix}$$\n",
        dummy,
    )
    fb = fracs.split("$$")[1]
    assert r"\frac{1}{2}" in fb and r"\frac{5}{2}" in fb, fracs
    assert re.search(
        r"\\frac\{1\}\{2\}\s*\\\\\\\\\n\s*\\frac\{5\}\{2\}", fb
    ), fracs

    # hats still normalized
    hats = adapt_markdown("$\\hat{\\jmath}$\n", dummy)
    assert r"\hat{\mathrm{j}}" in hats, hats

    # Vectors.md house-price matrix: \$300 must not stay (GFM re-opens math)
    money = adapt_markdown(
        "$$\\begin{bmatrix} 2{,}600 \\\\\\\\ \\$300{,}000 \\end{bmatrix}$$\n",
        dummy,
    )
    assert r"\$" not in money, money
    assert "＄300" in money, money

    # \{ \} / _1 → fullwidth braces OUTSIDE $ with spaces + Unicode subscripts
    braces = adapt_markdown("$\\{\\vec{v}_1,\\vec{v}_2\\}$\n", dummy)
    assert "｛" in braces and "｝" in braces, braces
    assert "₁" in braces and "₂" in braces, braces
    assert r"\{" not in braces and r"\lbrace" not in braces, braces
    assert "｛$" not in braces and "$｝" not in braces, braces
    assert re.search(
        r"｛\s+\$\\vec\{v\}₁\$,\s*\$\\vec\{v\}₂\$\s+｝", braces
    ), braces

    # screenshot line: glued ｛$ must become padded
    shot = adapt_markdown(
        "；在 $\\{\\vec{v}_1,\\vec{v}_2\\}$ 这组新基下，坐标变成\n",
        dummy,
    )
    assert "｛$" not in shot and "$｝" not in shot, shot
    assert re.search(
        r"｛\s+\$\\vec\{v\}₁\$,\s*\$\\vec\{v\}₂\$\s+｝", shot
    ), shot

    # \lbrace form + trailing space → outside math, padded
    pad = adapt_markdown("$\\mathrm{span}\\lbrace v,w\\rbrace $\n", dummy)
    assert r"\mathrm{span}" in pad, pad
    assert re.search(
        r"\$\\mathrm\{span\}\$｛\s+\$v\$,\s*\$w\$\s+｝", pad
    ), pad
    assert not re.search(r"\$｛[^$]*｝\$", pad), pad
    assert "｛$" not in pad and "$｝" not in pad, pad

    # already-fullwidth inside $ still extracted + padded
    fw = adapt_markdown("$｛\\vec{v}₁,\\vec{v}₂｝$\n", dummy)
    assert re.search(
        r"｛\s+\$\\vec\{v\}₁\$,\s*\$\\vec\{v\}₂\$\s+｝", fw
    ), fw
    assert "｛$" not in fw and "$｝" not in fw, fw

    # $x$ 乘 $\vec{v}_1$ → merged; Unicode subscripts;顿号 spans joined
    times = adapt_markdown(
        "配方变成「$x$ 乘 $\\vec{v}_1$、$y$ 乘 $\\vec{v}_2$」\n",
        dummy,
    )
    assert "乘 $" not in times, times
    assert r"x\vec{v}₁" in times and r"y\vec{v}₂" in times, times
    assert not re.search(r"\$[^$\n]+\$\s*、\s*\$", times), times

    # already-merged form with顿号 still joins
    times2 = adapt_markdown(
        "「 $x\\vec{v}_1$、$y\\vec{v}_2$ 」\n",
        dummy,
    )
    assert not re.search(r"\$[^$\n]+\$\s*、\s*\$", times2), times2
    assert r"x\vec{v}₁" in times2 and r"y\vec{v}₂" in times2, times2

    # Vectors screenshot: 、$y$ must pad; both spans kept
    axes = adapt_markdown(
        "- $x$ 轴、$y$ 轴的交点是**原点**\n",
        dummy,
    )
    assert "、$" not in axes, axes
    assert re.search(r"\$x\$.*、\s+\$y\$", axes), axes

    # Vectors screenshot: ;$c < 0$ → pad + \lt
    scale = adapt_markdown(
        "箭头长度按 $|c|$ 变化;$c < 0$ 时方向反转。\n",
        dummy,
    )
    assert ";$" not in scale, scale
    assert "$c < 0$" not in scale, scale
    assert r"\lt" in scale, scale
    assert re.search(r";\s+\$c\s*\\lt\s*0\$", scale), scale

    # Must not mangle HTML / blockquotes (relation ops are math-only)
    html = adapt_markdown(
        "> tip\n\n<p align=\"center\">\n<img src=\"a.png\">\n</p>\n\n$c < 0$\n",
        dummy,
    )
    assert html.startswith("> tip") or "\n> tip" in html or html.lstrip().startswith(
        "> tip"
    ), html
    assert "<p align=" in html and r"\lt p" not in html, html
    assert r"\lt" in html and "$c < 0$" not in html, html

    # Mid-sentence simple column → \\atop; do not split prose with $$
    mid = adapt_markdown(
        "若不把箭头钉在原点，会立刻出问题「eg.列向量 "
        "$\\begin{bmatrix} 2 \\\\ 1 \\end{bmatrix}$ 」：\n",
        dummy,
    )
    assert "eg.列向量" in mid and "」" in mid, mid
    assert any("eg.列向量" in ln and r"\atop" in ln for ln in mid.splitlines()), mid
    assert "bmatrix" not in mid, mid
    assert not re.search(r"eg\.列向量\s*\n\s*\$\$", mid), mid
    assert r"\left[2\atop 1\right]" in mid, mid

    # Figure-1 style: 例如 … 对应 stays one line with \\atop
    fig1 = adapt_markdown(
        "例如 $\\begin{bmatrix} 2 \\\\ 1 \\end{bmatrix}$ 对应：沿 $x$ 正方向走 $2$\n",
        dummy,
    )
    assert "$$" not in fig1, fig1
    assert r"\left[2\atop 1\right]" in fig1, fig1
    assert any(ln.startswith("例如") and "对应" in ln for ln in fig1.splitlines()), fig1

    # Whole-line inline matrix still promotes to $$
    whole = adapt_markdown(
        "$\\begin{bmatrix} 3 \\\\ -2 \\end{bmatrix}$\n",
        dummy,
    )
    assert whole.strip().startswith("$$"), whole
    assert re.search(r"3\s*\\\\\\\\\n\s*-2", whole), whole

    # Mid-sentence complex (3-row) → soft-promote to $$
    soft = adapt_markdown(
        "见 $\\begin{bmatrix} 1 \\\\ 2 \\\\ 3 \\end{bmatrix}$ 三行。\n",
        dummy,
    )
    assert "$$" in soft, soft
    assert soft.strip().startswith("见") or "\n见\n" in soft or soft.lstrip().startswith(
        "见"
    ), soft
    assert "三行" in soft, soft
    assert re.search(r"1\s*\\\\\\\\\n\s*2\s*\\\\\\\\\n\s*3", soft), soft

    # Keep \\textcolor (GitHub MathJax supports color; do not strip)
    colored = adapt_markdown(
        "$$\\begin{bmatrix} \\textcolor{red}{2} \\\\\\\\ "
        "\\textcolor{green}{3} \\end{bmatrix}$$\n",
        dummy,
    )
    assert r"\textcolor{red}{2}" in colored, colored
    assert r"\textcolor{green}{3}" in colored, colored

    # bmatrix with four file backslashes → \\atop; already-\\atop is idempotent
    already = adapt_markdown(
        "「eg.列向量 $\\begin{bmatrix}2\\\\\\\\1\\end{bmatrix}$ 」：\n",
        dummy,
    )
    assert r"\left[2\atop 1\right]" in already, already
    assert "bmatrix" not in already, already
    already2 = adapt_markdown(already, dummy)
    assert r"\left[2\atop 1\right]" in already2, already2
    atop_in = adapt_markdown(
        "例如 $\\left[2\\atop 1\\right]$ 对应\n",
        dummy,
    )
    assert r"\left[2\atop 1\right]" in atop_in, atop_in
    assert "$$" not in atop_in, atop_in

    print(f"self-test OK (adapt_md {VERSION})")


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
        nargs="*",
        type=Path,
        help="Markdown files to adapt (globs expanded by the shell)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="report files that need changes; do not write",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="run built-in regressions for \\, / matrix \\cr and exit",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"adapt_md {VERSION}",
    )
    args = parser.parse_args(argv)

    if args.self_test:
        self_test()
        return 0

    if not args.paths:
        print("no markdown files (or pass --self-test)", file=sys.stderr)
        return 2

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
