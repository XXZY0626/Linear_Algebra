# Obsidian → GitHub Markdown adapter

**版本：`1.0.4`**（2026-12-19；句中列向量改 `\atop`，复杂句中矩阵软提升 `$$`）

Obsidian notes often use `[[wikilinks]]` and multi-line `$$` math that look fine locally but break on GitHub blob preview. This tool rewrites notes **in place** to a GitHub-safe subset that Obsidian still renders.

## What it fixes

| Issue | Adaptation |
| --- | --- |
| `[[Note]]` / `[[Note\|label]]` / `[[Note#heading]]` | Relative Markdown links `[label](Note.md#heading)` |
| Display math glued to prose | Blank lines around `$$` fences |
| Soft-wrapped display equations | Join interior lines **only** when the block has no matrix/array env |
| Mid-line / EOL matrix `\\` eaten by CommonMark | Inside matrix envs → each row on its own line with **four** backslashes at EOL in the file (CM eats one level; MathJax must still see `\\`; mid-line `\cr` ignored) |
| Eaten matrix breaks (`2 \ 1`) | Restore then put four-backslash EOL breaks |
| `\,` `\;` `\!` `\:` (thin/med/neg space) | **Removed** — CommonMark turns `\,` into a literal comma (`3,\hat{i}`); juxtaposition/`\ ` is GH-safer |
| `\$300`（数学里的货币美元） | → 全角 `＄300`（GFM 会把裸 `$` 当成新的公式界符） |
| `\{` `\}` / `\lbrace` `\rbrace` | → fullwidth `｛｝`，挪到 `$` **外**并垫空格（`$｛a,b｝$` → `｛ $a$, $b$ ｝`；紧贴 `｛$` 时 GH 只渲染后一段） |
| Broken ı/ȷ macros (`\hat{\jmathmath}`) | Normalize then map to `\hat{\mathrm{i}}` / `\hat{\mathrm{j}}` |
| `\hat{\imath}` / `\hat{\jmath}` | → `\hat{\mathrm{i}}` / `\hat{\mathrm{j}}`（GitHub MathJax 常把后者原文泄漏） |
| `\textcolor{c}{...}` / `\color` | **保留**（GitHub MathJax 已加载 color；红/绿等命名色可用） |
| `$a$、$b$`（顿号隔开的相邻行内公式） | 合并为 `$a, b$`（顿号后第二段 `$` 在 GFM 常失败） |
| 整行只有 `$...bmatrix...$` 且含 `\\` | 提升为显示 `$$` 再直立分行 |
| 句中简单 2×1 `$...bmatrix/pmatrix...$` | 改写为 `$\left[a\atop b\right]$`（GFM 行内常不处理 array；`\atop` 双端可用，不拆文） |
| 句中复杂矩阵（≥3 行 / 多列 / `\textcolor` 等） | **软提升**为 `$$` + 四反斜杠分行；前后散文保留 |
| `$` 内侧空格 | 去掉（GFM 禁止 `$ ...$` / `$... $`） |
| `$x$ 乘 $\vec{v}$` | 收成 `$x\vec{v}$` |
| 中文 `「$` | 插入空格 `「 $` |
| `、$y$` / `;$c`（顿号、分号等紧贴开界 `$`） | 垫空格 `、 $y$` / `; $c…$`（否则第二段原文泄漏） |
| 数学内裸 `<` / `>` | → `\lt` / `\gt`（GFM 当 HTML，`$c < 0$` 整段泄漏） |
| `\vec{v}_1` / `\vec{v}_{1}` | → `\vec{v}₁` Unicode 下标（GFM 会把 `_` 当强调，整段 `$…$` 原文泄漏） |

Code fences (including `stl` / `html-embed`) are left untouched. `html-embed` cannot run on github.com — keep a static PNG above and/or `stl` below; tip readers in the note.

## Usage

From the repository root:

```bash
# rewrite specific notes
python tool/obsidian_github_md/adapt_md.py notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Vectors.md
python tool/obsidian_github_md/adapt_md.py notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Basis.md

# check only (exit 1 if changes needed)
python tool/obsidian_github_md/adapt_md.py --check notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Vectors.md

# built-in regressions (\, / matrix rows /顿号 / ｛$ / \lt …)
python tool/obsidian_github_md/adapt_md.py --self-test

# print version
python tool/obsidian_github_md/adapt_md.py --version
```

Recommended: run before commit/push of chapter `.md` files.

## 修改历史

| 版本 | 日期 | 说明 | 验收 |
| --- | --- | --- | --- |
| **`1.0.0`** | 2026-12-19 | 正式记版。累计：wikilink；`$$` 空行；剥 `\,`；四反斜杠矩阵行；Unicode 下标；`\{`/`\lbrace`→全角并挪到 `$` 外且垫空格；货币 `\$`→`＄`；`、$`/`;$` 垫空格；数学内 `<`→`\lt`（仅数学体）；hat/textcolor/乘号合并等。`--self-test` 锁回归。 | 用户确认 [Vectors.md](../../notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Vectors.md) 与 [Linear_Combinations_Span_Basis.md](../../notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Basis.md) 本地 Obsidian + GitHub blob 预览无问题（相对 commit `097f4b9` 及本版） |
| **`1.0.1`** | 2026-12-19 | 行内 `bmatrix` **仅整行**才提升为 `$$`；句中「eg.列向量 $…$」保持行内，避免引号被显示公式拆断 | 恢复 Vectors §4 用户原文；Obsidian 仍为直立列向量 |
| **`1.0.2`** | 2026-12-19 | 句中矩阵：不提升 + **四反斜杠**加固行断；整行仍升 `$$`；self-test 锁「eg.列向量」与整行提升 | `--self-test`；Vectors 跑适配后句中举例不拆文 |
| **`1.0.3`** | 2026-12-19 | **不再剥** `\textcolor`（GH MathJax 支持）；Vectors 房价列向量红/绿保留 | 用户图示 + `--self-test` 锁 `\textcolor{red/green}` |
| **`1.0.4`** | 2026-12-19 | 句中简单列向量 → `\left[a\atop b\right]`；复杂句中软升 `$$`；整行仍升 `$$` | 图1「例如…对应」+ eg. 引号不拆；`--self-test`；Vectors 适配后 GH 直立 |

## Design choice

**One source of truth** — the committed `.md` is the Obsidian note. Prefer GitHub-safe syntax that Obsidian accepts (Markdown links + standard MathJax/KaTeX) over maintaining dual files.

### Escaping note (matrices / subscripts)

GitHub’s Markdown pass consumes trailing `\\` (hard line break) before MathJax, so even

```tex
$$\begin{bmatrix}
3 \\
-2
\end{bmatrix}$$
```

can render as a horizontal `[ 3 - 2 ]`. This adapter writes **four** backslashes at EOL in the file so MathJax still sees a row break. Digit subscripts become Unicode (`₁`) so GFM emphasis cannot split `$…$`.

## Known remaining gaps

- Obsidian-only callouts / Dataview / embed syntax beyond simple `![[image]]` may still differ on GitHub.
- `html-embed` fences are **not** rewritten and **do not** execute on github.com blob preview — dual-track: PNG (+ optional `stl`) for GitHub, embed for Obsidian.
- Very large fenced `stl` blocks are unchanged (by design).
- Bare `<` / `>` inside math are rewritten to `\lt` / `\gt`; other HTML-confusable tokens (e.g. raw `\|` in tables) may still need care.
- Mid-sentence inline `bmatrix` stays in prose with four-backslash row breaks; if GH still flattens a rare case, lift that example to a dedicated `$$` block by hand.
- Nested fullwidth sets / braces mixed with ASCII `\{` inside one span are rare; re-run `--self-test` after rule changes. Display `$$` sets with fullwidth braces are left as-is (usually fine on GH).
