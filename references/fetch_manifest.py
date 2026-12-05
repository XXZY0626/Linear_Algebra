#!/usr/bin/env python3
"""按 manifest.csv 下载并校验外部参考资料。

只使用标准库。文件统一下载到 references/.cache/（不入库），
SHA-256 不一致时删除该文件并报错。
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import shutil
import sys
import urllib.request
from pathlib import Path

CACHE_PREFIX = "references/.cache"


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path("references/manifest.csv"),
        help="清单 CSV 路径（默认 references/manifest.csv）",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="仓库根目录（默认脚本所在目录的上一级）",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="即使本地文件已存在也重新下载",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    manifest = args.manifest if args.manifest.is_absolute() else root / args.manifest

    if not manifest.exists():
        print(f"找不到清单：{manifest}", file=sys.stderr)
        print("请先把 manifest.example.csv 复制为 manifest.csv 并填写 sha256。", file=sys.stderr)
        return 2

    ok = skipped = failed = 0
    with manifest.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    for row in rows:
        rid = row.get("id", "<no-id>")
        local_rel = row.get("local_path", "")
        expected = (row.get("sha256") or "").strip().lower()
        url = row.get("source_url", "").strip()

        if not local_rel.startswith(CACHE_PREFIX + "/"):
            print(f"[{rid}] 拒绝下载：local_path 必须位于 {CACHE_PREFIX}/ 下", file=sys.stderr)
            failed += 1
            continue
        if expected in ("", "fill_after_download"):
            print(f"[{rid}] 跳过：sha256 未填写")
            skipped += 1
            continue

        dest = (root / local_rel).resolve()
        if not dest.is_relative_to(root / CACHE_PREFIX):
            print(f"[{rid}] 拒绝下载：路径越界 {dest}", file=sys.stderr)
            failed += 1
            continue

        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists() and not args.force and sha256_of(dest) == expected:
            print(f"[{rid}] 已存在且校验通过：{local_rel}")
            ok += 1
            continue

        tmp = dest.with_suffix(dest.suffix + ".part")
        try:
            print(f"[{rid}] 下载 {url}")
            with urllib.request.urlopen(url, timeout=60) as resp, tmp.open("wb") as out:
                shutil.copyfileobj(resp, out)
            actual = sha256_of(tmp)
            if actual != expected:
                tmp.unlink(missing_ok=True)
                print(f"[{rid}] SHA-256 不匹配：expected={expected} actual={actual}", file=sys.stderr)
                failed += 1
                continue
            tmp.replace(dest)
            print(f"[{rid}] 完成：{local_rel}")
            ok += 1
        except Exception as exc:
            tmp.unlink(missing_ok=True)
            print(f"[{rid}] 下载失败：{exc}", file=sys.stderr)
            failed += 1

    print(f"\n汇总：成功 {ok}，跳过 {skipped}，失败 {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
