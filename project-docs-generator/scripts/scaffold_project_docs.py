#!/usr/bin/env python3
from __future__ import annotations

import argparse
import datetime as dt
import sys
from pathlib import Path


def _skill_dir() -> Path:
    return Path(__file__).resolve().parents[1]


def _template_root() -> Path:
    return _skill_dir() / "assets" / "templates" / "standard"


def _render_template(template_path: Path, placeholders: dict[str, str]) -> str:
    content = template_path.read_text(encoding="utf-8")
    for key, value in placeholders.items():
        content = content.replace(f"{{{{{key}}}}}", value)
    return content


def _write_file(path: Path, content: str, *, overwrite: bool, dry_run: bool) -> bool:
    if path.exists() and not overwrite:
        print(f"[SKIP] Exists: {path}")
        return False
    if dry_run:
        print(f"[DRY] Write: {path}")
        return True
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"[OK] Wrote: {path}")
    return True


def _should_include(rel_path: Path, *, with_specs: bool, with_epics: bool, with_ops: bool, with_compliance: bool) -> bool:
    rel_posix = rel_path.as_posix()
    if rel_posix.startswith("specs/"):
        return with_specs
    if rel_posix.startswith("epics/"):
        return with_epics
    if rel_posix.startswith("docs/07-operations/"):
        return with_ops
    if rel_posix.startswith("docs/06-compliance/"):
        return with_compliance
    return True


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Scaffold a docs-as-code project documentation set.")
    parser.add_argument("--root", default=".", help="Repo root path (default: current directory).")
    parser.add_argument("--project-name", required=True, help="Project/product name for templates.")
    parser.add_argument("--owner", default="TBD", help="Default owner/role/team for docs (template metadata).")
    parser.add_argument("--status", default="Draft", help="Default document status (template metadata).")
    parser.add_argument("--with-specs", action="store_true", help="Create specs/ contract scaffolding.")
    parser.add_argument("--with-epics", action="store_true", help="Create epics/ backlog scaffolding.")
    parser.add_argument("--with-ops", action="store_true", help="Create docs/07-operations scaffolding.")
    parser.add_argument("--with-compliance", action="store_true", help="Create docs/06-compliance scaffolding.")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite existing files.")
    parser.add_argument("--dry-run", action="store_true", help="Print actions without writing files.")
    args = parser.parse_args(argv)

    repo_root = Path(args.root).expanduser().resolve()
    if not repo_root.exists():
        print(f"[ERROR] Root does not exist: {repo_root}", file=sys.stderr)
        return 2

    template_root = _template_root()
    if not template_root.exists():
        print(f"[ERROR] Missing templates: {template_root}", file=sys.stderr)
        return 2

    placeholders = {
        "PROJECT_NAME": args.project_name.strip(),
        "OWNER": args.owner.strip() or "TBD",
        "STATUS": args.status.strip() or "Draft",
        "LAST_UPDATED": dt.date.today().isoformat(),
    }

    created_any = False
    for template_path in sorted(template_root.rglob("*.tmpl")):
        rel = template_path.relative_to(template_root)
        if not _should_include(
            rel,
            with_specs=args.with_specs,
            with_epics=args.with_epics,
            with_ops=args.with_ops,
            with_compliance=args.with_compliance,
        ):
            continue

        output_rel = Path(rel.as_posix()[: -len(".tmpl")])
        output_path = repo_root / output_rel
        rendered = _render_template(template_path, placeholders)
        did_write = _write_file(output_path, rendered, overwrite=args.overwrite, dry_run=args.dry_run)
        created_any = created_any or did_write

    if not created_any:
        print("[INFO] No files were created or updated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

