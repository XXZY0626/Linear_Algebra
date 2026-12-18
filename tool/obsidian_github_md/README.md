# Obsidian → GitHub Markdown adapter

Obsidian notes often use `[[wikilinks]]` and multi-line `$$` math that look fine locally but break on GitHub blob preview. This tool rewrites notes **in place** to a GitHub-safe subset that Obsidian still renders.

## What it fixes

| Issue | Adaptation |
| --- | --- |
| `[[Note]]` / `[[Note\|label]]` / `[[Note#heading]]` | Relative Markdown links `[label](Note.md#heading)` |
| Display math glued to prose | Blank lines around `$$` fences |
| Soft-wrapped display equations | Join interior lines **after** rewriting row breaks |
| Mid-line matrix `\\` eaten by CommonMark | Inside `bmatrix` / `pmatrix` / `vmatrix` / `matrix` / `array` / `cases` → `\cr` (MathJax/KaTeX OK; Obsidian OK) |
| Eaten matrix breaks (`2 \ 1`) | Restore then convert to `\cr` |
| `\,` `\;` `\!` `\:` (thin/med/neg space) | **Removed** — CommonMark turns `\,` into a literal comma (`3,\hat{i}`); juxtaposition/`\ ` is GH-safer |
| `\{` `\}` | → `\lbrace` / `\rbrace`（CommonMark 会吃掉反斜杠） |
| Broken ı/ȷ macros (`\hat{\jmathmath}`) | Normalize then map to `\hat{\mathrm{i}}` / `\hat{\mathrm{j}}` |
| `\hat{\imath}` / `\hat{\jmath}` | → `\hat{\mathrm{i}}` / `\hat{\mathrm{j}}`（GitHub MathJax 常把后者原文泄漏） |
| `\textcolor{c}{...}` | 剥成内层正文（GitHub 颜色宏不可靠） |
| `$a$、$b$`（顿号隔开的相邻行内公式） | 合并为 `$a,\ b$` |
| Inline `$...bmatrix...$` with `\\` | Promote to display `$$`, then `\cr` |

Code fences (including `stl` / `html-embed`) are left untouched. `html-embed` cannot run on github.com — keep a static PNG above and/or `stl` below; tip readers in the note.

## Usage

From the repository root:

```bash
# rewrite specific notes
python tool/obsidian_github_md/adapt_md.py notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Vectors.md
python tool/obsidian_github_md/adapt_md.py notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Bases.md

# check only (exit 1 if changes needed)
python tool/obsidian_github_md/adapt_md.py --check notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Vectors.md

# built-in regressions (\, / matrix \cr)
python tool/obsidian_github_md/adapt_md.py --self-test
```

Recommended: run before commit/push of chapter `.md` files.

## Design choice

**One source of truth** — the committed `.md` is the Obsidian note. Prefer GitHub-safe syntax that Obsidian accepts (Markdown links + standard MathJax/KaTeX) over maintaining dual files.

### Escaping note (matrices)

GitHub’s Markdown pass unescapes mid-line `\\` before MathJax, so one-line

`$$\begin{bmatrix} 3 \\ -2 \end{bmatrix}$$`

becomes a horizontal `[ 3 - 2 ]`. This adapter rewrites env row breaks to `\cr`:

`$$\begin{bmatrix} 3 \cr -2 \end{bmatrix}$$`

(Equivalent TeX; works in Obsidian MathJax too.) Putting `\\` only at end-of-line inside a multi-line `$$` also works on GitHub, but `\cr` stays safe after we join soft-wrapped display lines.

## Known remaining gaps

- Obsidian-only callouts / Dataview / embed syntax beyond simple `![[image]]` may still differ on GitHub.
- `html-embed` fences are **not** rewritten and **do not** execute on github.com blob preview — dual-track: PNG (+ optional `stl`) for GitHub, embed for Obsidian.
- Inline math containing raw `<` (e.g. `$c<0$`) can still confuse GitHub HTML; prefer `$c < 0$`.
- Very large fenced `stl` blocks are unchanged (by design).
