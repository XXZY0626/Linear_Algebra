# Obsidian → GitHub Markdown adapter

Obsidian notes often use `[[wikilinks]]` and multi-line `$$` math that look fine locally but break on GitHub blob preview. This tool rewrites notes **in place** to a GitHub-safe subset that Obsidian still renders.

## What it fixes

| Issue | Adaptation |
| --- | --- |
| `[[Note]]` / `[[Note\|label]]` / `[[Note#heading]]` | Relative Markdown links `[label](Note.md#heading)` |
| Display math glued to prose | Blank lines around `$$` fences |
| Soft-wrapped display equations | Join interior lines (keeps array `\\` row breaks) |
| Eaten matrix breaks (`2 \ 1`) | Restore `\\` inside `bmatrix` / `pmatrix` / … |
| Broken ı/ȷ macros (`\hat{\jmathmath}`) | Normalize to `\hat{\imath}` / `\hat{\jmath}` |
| Inline `$...bmatrix...$` with `\\` | Promote to display `$$` (GitHub eats `\\` inside single `$`) |

Code fences (including `stl` / `html-embed`) are left untouched.

## Usage

From the repository root:

```bash
# rewrite specific notes
python tool/obsidian_github_md/adapt_md.py notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Vectors.md
python tool/obsidian_github_md/adapt_md.py notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Linear_Combinations_Span_Bases.md

# check only (exit 1 if changes needed)
python tool/obsidian_github_md/adapt_md.py --check notebooks/3Blue1Brown_The_Essence_Of_Linear_Algebra/Vectors.md
```

Recommended: run before commit/push of chapter `.md` files.

## Design choice

**One source of truth** — the committed `.md` is the Obsidian note. Prefer GitHub-safe syntax that Obsidian accepts (Markdown links + standard MathJax/KaTeX) over maintaining dual files.

## Known remaining gaps

- Obsidian-only callouts / Dataview / embed syntax beyond simple `![[image]]` may still differ on GitHub.
- `textcolor` and some custom macros depend on GitHub MathJax support.
- Very large fenced `stl` blocks are unchanged (by design).
