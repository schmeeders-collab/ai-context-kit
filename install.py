#!/usr/bin/env python3
"""Install the ai_context spine template into a project.

Usage::

    python3 install.py /path/to/project --project "My Project" --owner Robert
    python3 install.py /path/to/project --todo

Existing files are never overwritten unless ``--force`` is given. Standard library only.
"""

from __future__ import annotations

import argparse
import datetime
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent / "template"
TODO_MARK = "TODO(setup)"
GITIGNORE_MARK = "# ai_context spine"
GITIGNORE_BLOCK = f"""
{GITIGNORE_MARK}: personal agent settings stay local, shared settings are committed
/.claude/settings.local.json
/.claude/launch.json
/.agents/
/.codex-remote-attachments/
"""
SKIP_DIRS = {".git", ".venv", "node_modules", "__pycache__", "template"}


def template_files() -> list[Path]:
    """List the template files, relative to the template folder.

    :return: Sorted relative paths.
    """
    return sorted(p.relative_to(TEMPLATE) for p in TEMPLATE.rglob("*") if p.is_file() and "__pycache__" not in p.parts)


def render(text: str, values: dict[str, str]) -> str:
    """Replace ``{{KEY}}`` placeholders.

    :param text: Template text.
    :param values: Placeholder values by key.
    :return: The text with every known placeholder replaced.
    """
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def install(target: Path, values: dict[str, str], *, force: bool = False, dry_run: bool = False) -> tuple[list[str], list[str]]:
    """Copy the template into ``target``.

    :param target: Project root.
    :param values: Placeholder values by key.
    :param force: Overwrite files that already exist.
    :param dry_run: Report only; write nothing.
    :return: The relative paths written and the relative paths skipped because they exist.
    """
    written, skipped = [], []
    for relative in template_files():
        destination = target / str(relative).replace("__MONTH__", values["MONTH"])
        name = str(destination.relative_to(target))
        if destination.exists() and not force:
            skipped.append(name)
            continue
        written.append(name)
        if dry_run:
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(render((TEMPLATE / relative).read_text(encoding="utf-8"), values), encoding="utf-8")

    gitignore = target / ".gitignore"
    existing = gitignore.read_text(encoding="utf-8") if gitignore.exists() else ""
    if GITIGNORE_MARK not in existing:
        written.append(".gitignore (spine block appended)")
        if not dry_run:
            gitignore.write_text(existing.rstrip("\n") + ("\n" if existing else "") + GITIGNORE_BLOCK, encoding="utf-8")
    return written, skipped


def todos(target: Path) -> list[str]:
    """Find the setup placeholders still present in a project.

    :param target: Project root.
    :return: ``path:line: text`` for each remaining marker. A marker written in backticks is a
        mention, not a gap, and is not listed.
    """
    found = []
    for path in sorted(target.rglob("*")):
        if not path.is_file() or path.suffix not in {".md", ".json", ".py", ".toml"}:
            continue
        if SKIP_DIRS.intersection(path.relative_to(target).parts) or path.name == "install.py":
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        found += [f"{path.relative_to(target)}:{n}: {line.strip()}" for n, line in enumerate(lines, 1) if TODO_MARK in line.replace(f"`{TODO_MARK}`", "")]
    return found


def main(argv: list[str] | None = None) -> int:
    """Run the installer.

    :param argv: Arguments; defaults to the process arguments.
    :return: Process exit code.
    """
    parser = argparse.ArgumentParser(description="Install the ai_context spine into a project.")
    parser.add_argument("target", type=Path, help="project root (an existing folder)")
    parser.add_argument("--project", help="project name as written in the documents")
    parser.add_argument("--owner", help="the person agents answer to, as the rules should name them")
    parser.add_argument("--date", default=datetime.date.today().isoformat(), help="install date, YYYY-MM-DD (default: today)")
    parser.add_argument("--force", action="store_true", help="overwrite files that already exist")
    parser.add_argument("--dry-run", action="store_true", help="show what would be written")
    parser.add_argument("--todo", action="store_true", help="only list the remaining TODO(setup) markers")
    args = parser.parse_args(argv)

    target = args.target.resolve()
    if not target.is_dir():
        parser.error(f"{target} is not a folder")
    if not args.todo:
        if not args.project or not args.owner:
            parser.error("--project and --owner are required")
        try:
            date = datetime.date.fromisoformat(args.date)
        except ValueError:
            parser.error("--date must be YYYY-MM-DD")
        values = {
            "PROJECT": args.project,
            "OWNER": args.owner,
            "DATE": date.isoformat(),
            "MONTH": date.strftime("%Y-%m"),
            "MONTH_NAME": date.strftime("%B %Y"),
        }
        written, skipped = install(target, values, force=args.force, dry_run=args.dry_run)
        verb = "would write" if args.dry_run else "wrote"
        for name in written:
            print(f"{verb}  {name}")
        for name in skipped:
            print(f"kept     {name} (exists; compare it with the template by hand)")
        if args.dry_run:
            return 0

    remaining = todos(target)
    print(f"\n{len(remaining)} {TODO_MARK} markers left to fill in:" if remaining else f"\nNo {TODO_MARK} markers left.")
    for line in remaining:
        print(f"  {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
