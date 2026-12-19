# Obsidian → GitHub Markdown adapter

Obsidian notes often use `[[wikilinks]]` and multi-line `$$` math that look fine locally but break on GitHub blob preview. This tool rewrites notes **in place** to a GitHub-safe subset that Obsidian still renders.

## What it fixes

| Issue | Adaptation |
| --- | --- |
| `[[Note]]` / `[[Note\|label]]` / `[[Note#heading]]` | Relative Markdown links `[label](Note.md#heading)` |
| Display math glued to prose | Blank lines around `$$` fences |
| Soft-wrapped display equations | Join interior lines **only** when the block has no matrix/array env |
| Mid-line matrix `\\` eaten by CommonMark | Inside `bmatrix` / `pmatrix` / `vmatrix` / `matrix` / `array` / `cases` → each row on its own line with `\\` at EOL (`\cr` is ignored by GitHub MathJax) |
| Eaten matrix breaks (`2 \ 1`) | Restore then put `\\` at EOL |
| `\,` `\;` `\!` `\:` (thin/med/neg space) | **Removed** — CommonMark turns `\,` into a literal comma (`3,\hat{i}`); juxtaposition/`\ ` is GH-safer |
| `\{` `\}` | → `\lbrace` / `\rbrace`（CommonMark 会吃掉反斜杠） |
| Broken ı/ȷ macros (`\hat{\jmathmath}`) | Normalize then map to `\hat{\mathrm{i}}` / `\hat{\mathrm{j}}` |
| `\hat{\imath}` / `\hat{\jmath}` | → `\hat{\mathrm{i}}` / `\hat{\mathrm{j}}`（GitHub MathJax 常把后者原文泄漏） |
| `\textcolor{c}{...}` | 剥成内层正文（GitHub 颜色宏不可靠） |
| `$a$、$b$`（顿号隔开的相邻行内公式） | 合并为 `$a, b$`（顿号后第二段 `$` 在 GFM 常失败） |
| Inline `$...bmatrix...$` with `\\` | Promote to display `$$`, then multiline rows |
| `$` 内侧空格 | 去掉（GFM 禁止 `$ ...$` / `$... $`） |
| `$x$ 乘 $\vec{v}$` | 收成 `$x\vec{v}$` |
| 中文 `「$` | 插入空格 `「 $` |
| bare `\vec{v}_1` | → `\vec{v}_{1}`（裸下标靠近 `$`/顿号时易拆坏 GFM 定界） |

Code fences (including `stl` / `html-embed`) are left untouched. `html-embed` cannot run on github.com — keep a static PNG above and/or `stl` below; tip readers in the note.

## Usage

From the repository root:

```bash
# rewrite specific notes
python tool/obsidian_github_md/adapt_md.py notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Vectors.md
python tool/obsidian_github_md/adapt_md.py notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Bases.md

# check only (exit 1 if changes needed)
python tool/obsidian_github_md/adapt_md.py --check notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Vectors.md

# built-in regressions (\, / matrix rows /顿号)
python tool/obsidian_github_md/adapt_md.py --self-test
```

Recommended: run before commit/push of chapter `.md` files.

## Design choice

**One source of truth** — the committed `.md` is the Obsidian note. Prefer GitHub-safe syntax that Obsidian accepts (Markdown links + standard MathJax/KaTeX) over maintaining dual files.

### Escaping note (matrices)

GitHub’s Markdown pass unescapes mid-line `\\` before MathJax, so one-line

`$$\begin{bmatrix} 3 \\ -2 \end{bmatrix}$$`

becomes a horizontal `[ 3 - 2 ]`. Mid-line `\cr` is also ignored there. This adapter rewrites each row onto its own line with `\\` at EOL:

```tex
$$\begin{bmatrix}
3 \\
-2
\end{bmatrix}$$
```

(Works in Obsidian MathJax/KaTeX too.)

## Known remaining gaps

- Obsidian-only callouts / Dataview / embed syntax beyond simple `![[image]]` may still differ on GitHub.
- `html-embed` fences are **not** rewritten and **do not** execute on github.com blob preview — dual-track: PNG (+ optional `stl`) for GitHub, embed for Obsidian.
- Inline math containing raw `<` (e.g. `$c<0$`) can still confuse GitHub HTML; prefer `$c < 0$`.
- Very large fenced `stl` blocks are unchanged (by design).
