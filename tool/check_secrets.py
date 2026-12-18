#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pre-upload secrets / machine-fingerprint scan for Linear_Algebra.

Run from repo root::

    python tool/check_secrets.py

Exit 0 = clean; 1 = problems found; 2 = usage/environment error.
Read-only: does not modify files. Reports path + category only (no secret bodies).
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FORBIDDEN_NAMES = {
    ".env",
    ".env.local",
    "credentials.json",
    "token.json",
    "id_rsa",
    "id_ed25519",
    "gh_hosts.yml",
    "hosts.yml",
    ".gitconfig",
    ".pypirc",
}
FORBIDDEN_DIRS = {
    ".git",
    ".venv",
    "venv",
    ".idea",
    ".local",
    ".cache",
    "__pycache__",
    ".ipynb_checkpoints",
    ".obsidian",
}
FORBIDDEN_SUFFIXES = {".pem", ".key", ".p12", ".pfx"}

PATTERNS = [
    ("GitHub token", re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}")),
    ("OpenAI key", re.compile(r"sk-[A-Za-z0-9]{20,}")),
    ("AWS access key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("私钥块", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
    ("带权限的 URL", re.compile(r"https?://[^/\s:@]+:[^/\s@]+@")),
    ("本机代理", re.compile(r"127\.0\.0\.1:7890|localhost:7890")),
    ("Windows 绝对路径", re.compile(r"[A-Za-z]:\\Users\\|\bF:\\Product\\|\bE:\\code\\")),
    (
        "密码赋值",
        re.compile(
            r"(?i)(?:password|passwd|secret|api[_-]?key)\s*[:=]\s*['\"][^'\"]{6,}['\"]"
        ),
    ),
]

TEXT_SUFFIXES = {
    ".md",
    ".py",
    ".json",
    ".toml",
    ".yaml",
    ".yml",
    ".txt",
    ".html",
    ".gitignore",
    ".gitattributes",
}
DOC_ALLOW = {
    "tool/check_secrets.py",
    ".gitignore",
}


def iter_files():
    for cur, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in FORBIDDEN_DIRS]
        for name in files:
            full = Path(cur) / name
            yield full, full.relative_to(ROOT)


def main() -> int:
    problems: list[str] = []
    print(f"scan root: {ROOT}\n")

    print("[1/3] forbidden names ...")
    for full, rel in iter_files():
        if rel.name in FORBIDDEN_NAMES or rel.suffix.lower() in FORBIDDEN_SUFFIXES:
            problems.append(f"敏感文件: {rel.as_posix()}")

    print("[2/3] text patterns ...")
    for full, rel in iter_files():
        rel_s = rel.as_posix()
        if rel_s in DOC_ALLOW:
            continue
        if rel.suffix.lower() not in TEXT_SUFFIXES and rel.name not in {
            ".gitignore",
            ".gitattributes",
        }:
            continue
        try:
            text = full.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for label, pat in PATTERNS:
            for m in pat.finditer(text):
                line_no = text[: m.start()].count("\n") + 1
                problems.append(f"{rel_s}:{line_no} [{label}]")

    print("[3/3] staged files ...")
    if (ROOT / ".git").exists():
        try:
            staged = subprocess.run(
                ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=True,
            ).stdout.splitlines()
        except (subprocess.CalledProcessError, FileNotFoundError):
            staged = []
        for name in staged:
            if Path(name).name in FORBIDDEN_NAMES:
                problems.append(f"暂存敏感文件: {name}")

    if problems:
        print("\nBLOCKED:")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("\nclean")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
