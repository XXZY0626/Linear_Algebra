# Agent / collaborator reproduce guide (Linear_Algebra)

Sanitized steps to reproduce the **dense in-block graph** and dual md/ipynb workflow. Use **repository-relative paths only**.

## Goal

Open **this repository root** as an Obsidian vault → red「线性代数知识库」→ `notebooks` → MIT course folders → knowledge-point notes (Folders to Graph **`block.*`**). Content is shared with the PML submodule; graph/plugin config is **separate**.

## Prerequisites

- Obsidian **≥ 1.15.1**
- Python 3 (required **once** to generate local `.obsidian/plugins/folders2graph/` via `apply.py`; `.obsidian/` is gitignored)
- Optional: Python venv + `requirements.txt` for Jupyter

## Steps

```bash
git clone https://github.com/XXZY0626/Linear_Algebra.git
cd Linear_Algebra
```

**Obsidian (dense graph)**

```bash
cd tool/Obsidian全局图谱插件工具
python apply.py
python apply.py --check
```

1. Obsidian → Open folder as vault → **this repo root**.
2. Trust author and enable plugins.
3. `Ctrl + G` → expect notebooks layer + two MIT courses + notes.
4. Do **not** click Folders to Graph community “Update”.

**Jupyter (optional)**

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

## Do not

- Commit `.obsidian/` session files, `.venv/`, `.local/`, or absolute machine paths.
- Assume opening this folder inside the PML tree as a nested vault; for the sparse **global** map, open the PML repo root instead ([Probabilistic_Machine_Learning](https://github.com/XXZY0626/Probabilistic_Machine_Learning)).

## Verify

- Graph: root label「线性代数知识库»; `tool/` excluded; README / `*目录*` / `*串联*` hidden by patterns after patch settings in local `data.json` (created with apply or copied from a maintainer template).
- Human README: [README.md](README.md). Patch notes: [tool/Obsidian全局图谱插件工具/README.md](tool/Obsidian全局图谱插件工具/README.md).

## Privacy

Published tree is desensitized. Local `.obsidian/` after `apply.py` stays on your machine—do not push it (see `.gitignore`).
