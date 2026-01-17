#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path


LINK_RE = re.compile(r"\[[^\]]*]\(([^)]+)\)")
IGNORE_DIRS = {".git", ".venv", ".mypy_cache", ".pytest_cache", ".tox", "build", "coverage", "dist", "node_modules"}


@dataclass(frozen=True)
class BrokenLink:
    source_file: Path
    target_raw: str
    resolved_path: Path


def _is_external(target: str) -> bool:
    lower = target.lower()
    if lower.startswith("#"):
        return True
    return any(lower.startswith(prefix) for prefix in ("http://", "https://", "mailto:", "tel:"))


def _strip_fragment_and_query(target: str) -> str:
    target = target.split("#", 1)[0]
    target = target.split("?", 1)[0]
    return target.strip()


def _resolve_target(repo_root: Path, source_file: Path, target: str) -> Path | None:
    target = target.strip()
    if not target or _is_external(target):
        return None
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1].strip()

    target_path = _strip_fragment_and_query(target)
    if not target_path:
        return None

    if target_path.startswith("/"):
        return (repo_root / target_path.lstrip("/")).resolve()
    return (source_file.parent / target_path).resolve()


def _iter_markdown_files(root: Path) -> list[Path]:
    return sorted(
        p
        for p in root.rglob("*.md")
        if p.is_file() and not any(part in IGNORE_DIRS for part in p.parts)
    )


def _extract_targets(markdown_text: str) -> list[str]:
    return [m.group(1).strip() for m in LINK_RE.finditer(markdown_text)]


def _try_relative(path: Path, root: Path) -> Path:
    try:
        return path.relative_to(root)
    except ValueError:
        return path


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Check repo-local Markdown links for missing targets.")
    parser.add_argument("--root", default=".", help="Repo root to scan (default: current directory).")
    args = parser.parse_args(argv)

    repo_root = Path(args.root).expanduser().resolve()
    if not repo_root.exists():
        print(f"[ERROR] Root does not exist: {repo_root}", file=sys.stderr)
        return 2

    broken: list[BrokenLink] = []
    md_files = _iter_markdown_files(repo_root)
    for md_file in md_files:
        try:
            text = md_file.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        for raw_target in _extract_targets(text):
            resolved = _resolve_target(repo_root, md_file, raw_target)
            if resolved is None:
                continue
            if not resolved.exists():
                broken.append(BrokenLink(source_file=md_file, target_raw=raw_target, resolved_path=resolved))

    if not broken:
        print(f"[OK] No broken links found across {len(md_files)} markdown files.")
        return 0

    print(f"[FAIL] Found {len(broken)} broken link(s):")
    for item in broken:
        rel_src = _try_relative(item.source_file, repo_root)
        rel_dst = _try_relative(item.resolved_path, repo_root)
        print(f"- {rel_src}: ({item.target_raw}) -> {rel_dst}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
