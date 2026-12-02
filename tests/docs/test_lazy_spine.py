"""Tests that keep the ai_context spine and the agent instruction files in shape.

Each test enforces one rule from ``ai_context/conventions/_context.md`` ("Spine file
format") or ``AGENTS.md``. The failure message names the file and the fix.

This file comes from ai-context-kit and is the same in every project that uses the spine.
Change it in the kit, not here.
"""

import json
import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
SPINE_ROOTS = (ROOT / "ai_context", ROOT / "docs")
INSTRUCTION_FILES = (ROOT / "AGENTS.md", ROOT / "CLAUDE.md", ROOT / "README.md")
REQUIRED_FRONTMATTER = ("name", "description", "type")
ALLOWED_TYPES = {"index", "reference", "guide", "register", "log"}
HEADER_LINES = ("**Teaches:**", "**Read when:**", "**Write when:**")
MAX_INDEX_LINE = 200
LINK_PATTERN = re.compile(r"\]\(([^)\s]+)\)")
SYNC_BLOCK = re.compile(r"<!-- sync-rule:start -->(.*?)<!-- sync-rule:end -->", re.DOTALL)
HARD_RULE = re.compile(r"^## .*ABSOLUTE RULES?$", re.MULTILINE)
REQUIRED_HARD_RULES = ("## Uncertainty: ABSOLUTE RULE", "## Git and version control: ABSOLUTE RULES")
DATED_HANDOFF = re.compile(r"handoff-\d{4}-\d{2}-\d{2}\.md", re.IGNORECASE)


def _parse_frontmatter(text: str) -> dict[str, str] | None:
    """Read simple ``key: value`` frontmatter from the top of a Markdown file.

    :param text: Full file contents.
    :return: The keys and raw values, or ``None`` when the file has no frontmatter.
    """
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    fields = {}
    for line in text[4:end].splitlines():
        key, sep, value = line.partition(":")
        if sep and not line.startswith(" "):
            fields[key.strip()] = value.split("#", 1)[0].strip()
    return fields


def _context_files() -> list[Path]:
    """List every ``_context.md`` under the spine roots, including skipped folders.

    :return: Sorted paths.
    """
    return sorted(path for root in SPINE_ROOTS for path in root.rglob("_context.md"))


def _generated_dirs() -> set[Path]:
    """Collect subfolders that a ``_context.md`` declares as generated or local-only.

    :return: Absolute paths the spine checks skip entirely.
    """
    skipped = set()
    for context in _context_files():
        fields = _parse_frontmatter(context.read_text(encoding="utf-8")) or {}
        names = fields.get("generated", "").strip("[]")
        for name in filter(None, (part.strip() for part in names.split(","))):
            skipped.add(context.parent / name)
    return skipped


def _is_skipped(path: Path, skipped: set[Path]) -> bool:
    """Tell whether a path is inside a generated folder or a Python cache.

    :param path: Path to test.
    :param skipped: Generated folders.
    :return: ``True`` when the path is in or below one of them.
    """
    if "__pycache__" in path.parts:
        return True
    return any(path == folder or folder in path.parents for folder in skipped)


def _spine_dirs() -> list[Path]:
    """List the spine roots and every non-generated folder below them.

    :return: Sorted folder paths.
    """
    skipped = _generated_dirs()
    folders = []
    for root in SPINE_ROOTS:
        folders.append(root)
        folders.extend(p for p in root.rglob("*") if p.is_dir() and not _is_skipped(p, skipped))
    return sorted(folders)


def _spine_contexts() -> list[Path]:
    """List the ``_context.md`` files of the non-generated spine folders.

    :return: Sorted paths that exist.
    """
    return [folder / "_context.md" for folder in _spine_dirs() if (folder / "_context.md").exists()]


def _markdown_files() -> list[Path]:
    """List every Markdown file the link rule applies to.

    :return: Instruction files and spine Markdown outside generated folders.
    """
    skipped = _generated_dirs()
    files = [path for path in INSTRUCTION_FILES if path.exists()]
    for root in SPINE_ROOTS:
        files.extend(p for p in root.rglob("*.md") if not _is_skipped(p, skipped))
    return sorted(files)


def _raw_links(path: Path) -> list[str]:
    """List the relative link targets written in a Markdown file.

    :param path: Markdown file.
    :return: Targets as written, without external links or pure anchors.
    """
    targets = []
    for raw in LINK_PATTERN.findall(path.read_text(encoding="utf-8")):
        if raw.startswith("#") or re.match(r"[a-z][a-z0-9+.-]*:", raw):
            continue
        targets.append(raw)
    return targets


def _link_targets(path: Path) -> set[Path]:
    """Resolve the relative links in a Markdown file.

    :param path: Markdown file.
    :return: Resolved target paths, URL-decoded and without anchors.
    """
    targets = set()
    for raw in _raw_links(path):
        target = unquote(raw.split("#", 1)[0])
        if target:
            targets.add((path.parent / target).resolve())
    return targets


def test_spine_roots_exist() -> None:
    """Require the two spine roots.

    :return: None.
    """
    missing = [str(root.relative_to(ROOT)) for root in SPINE_ROOTS if not root.is_dir()]
    assert not missing, f"Missing spine folders: {missing}"


def test_every_spine_folder_has_context() -> None:
    """Require a ``_context.md`` in every spine folder.

    :return: None.
    """
    missing = [str(d.relative_to(ROOT)) for d in _spine_dirs() if not (d / "_context.md").exists()]
    assert not missing, f"Add a _context.md (or declare the folder in the parent's generated: list) to: {missing}"


def test_context_files_have_frontmatter_and_headers() -> None:
    """Require frontmatter fields and the three header lines in each ``_context.md``.

    :return: None.
    """
    problems = []
    for context in _spine_contexts():
        text = context.read_text(encoding="utf-8")
        fields = _parse_frontmatter(text)
        name = context.relative_to(ROOT)
        if fields is None:
            problems.append(f"{name}: no frontmatter")
            continue
        problems += [f"{name}: missing '{key}'" for key in REQUIRED_FRONTMATTER if not fields.get(key)]
        if fields.get("type") not in ALLOWED_TYPES:
            problems.append(f"{name}: type must be one of {sorted(ALLOWED_TYPES)}")
        if "status" in fields:
            problems.append(f"{name}: status belongs in ai_context/plan/BUILD_SEQUENCE.md, not frontmatter")
        problems += [f"{name}: missing {line}" for line in HEADER_LINES if line not in text]
    assert not problems, "\n".join(problems)


def test_every_file_and_folder_is_indexed() -> None:
    """Require each folder's ``_context.md`` to link every sibling Markdown file and subfolder.

    :return: None.
    """
    skipped = _generated_dirs()
    unlisted = []
    for context in _spine_contexts():
        folder = context.parent
        targets = _link_targets(context)
        for child in folder.iterdir():
            if child.name == "_context.md" or _is_skipped(child, skipped):
                continue
            if child.is_dir():
                listed = child.resolve() in targets or (child / "_context.md").resolve() in targets
            elif child.suffix == ".md":
                listed = child.resolve() in targets
            else:
                continue
            if not listed:
                unlisted.append(f"{child.relative_to(ROOT)} (add it to {context.relative_to(ROOT)})")
    assert not unlisted, "Not indexed:\n" + "\n".join(unlisted)


def test_index_entries_are_one_short_line() -> None:
    """Keep index entries to a single line of at most ``MAX_INDEX_LINE`` characters.

    :return: None.
    """
    problems = []
    for context in _spine_contexts():
        lines = context.read_text(encoding="utf-8").splitlines()
        for number, line in enumerate(lines, 1):
            is_entry = re.match(r"(- |\| )", line) and "](" in line
            if not is_entry:
                continue
            where = f"{context.relative_to(ROOT)}:{number}"
            if len(line) > MAX_INDEX_LINE:
                problems.append(f"{where} is {len(line)} characters; move detail into the target file")
            following = lines[number] if number < len(lines) else ""
            if line.startswith("- ") and re.match(r"  +\S", following):
                problems.append(f"{where} continues onto the next line; keep entries to one line")
    assert not problems, "\n".join(problems)


def test_relative_links_resolve() -> None:
    """Require every relative link in agent and spine Markdown to point at a real path.

    :return: None.
    """
    broken = [
        f"{path.relative_to(ROOT)} -> {target}"
        for path in _markdown_files()
        for target in sorted(_link_targets(path))
        if not target.exists()
    ]
    assert not broken, "Broken links:\n" + "\n".join(broken)


def test_guides_name_their_code_location() -> None:
    """Require a ``**Location:**`` line in every guide under ``ai_context/guides``.

    :return: None.
    """
    guides = sorted(p for p in (ROOT / "ai_context" / "guides").glob("*.md") if p.name != "_context.md")
    missing = [p.name for p in guides if "**Location:**" not in p.read_text(encoding="utf-8")]
    assert not missing, f"Add a **Location:** line under the title of: {missing}"


def test_handoff_has_a_stable_name() -> None:
    """Require the single handoff ``docs/HANDOFF.md`` and no dated handoff file or link.

    :return: None.
    """
    assert (ROOT / "docs" / "HANDOFF.md").exists(), "docs/HANDOFF.md is the restart entry point; create it"
    dated_files = sorted(p.name for p in (ROOT / "docs").glob("*.md") if DATED_HANDOFF.fullmatch(p.name))
    assert not dated_files, f"Replace docs/HANDOFF.md instead of keeping dated handoffs: {dated_files}"
    linked = [
        f"{path.relative_to(ROOT)} -> {raw}"
        for path in _markdown_files()
        for raw in _raw_links(path)
        if DATED_HANDOFF.search(raw)
    ]
    assert not linked, "Link docs/HANDOFF.md, not a dated handoff:\n" + "\n".join(linked)


def test_human_landing_page_links_to_spine() -> None:
    """Require ``docs/README.md`` to link the agent-facing index beside it.

    :return: None.
    """
    readme = (ROOT / "docs" / "README.md").read_text(encoding="utf-8")
    assert "](_context.md)" in readme, "docs/README.md must link _context.md"


def test_agents_and_claude_files_stay_in_sync() -> None:
    """Enforce the sync rule shared by ``AGENTS.md`` and ``CLAUDE.md``.

    :return: None.
    """
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    claude = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    assert claude.splitlines()[0].strip() == "@AGENTS.md", "CLAUDE.md must start with @AGENTS.md"
    agents_block = SYNC_BLOCK.search(agents)
    claude_block = SYNC_BLOCK.search(claude)
    assert agents_block and claude_block, "Both files need the sync-rule block"
    assert agents_block.group(1) == claude_block.group(1), "The sync-rule blocks differ"
    assert "## Codex specifics" in agents, "AGENTS.md needs its Codex specifics section"
    assert "## Claude Code specifics" in claude, "CLAUDE.md needs its Claude Code specifics section"
    hard_rules = HARD_RULE.findall(SYNC_BLOCK.sub("", agents))
    claude_own = SYNC_BLOCK.sub("", claude)
    for heading in REQUIRED_HARD_RULES:
        assert heading in hard_rules, f"AGENTS.md lost its hard rule: {heading}"
    for heading in hard_rules:
        assert heading not in claude_own, f"Shared rules live in AGENTS.md only, not CLAUDE.md: {heading}"


def test_claude_settings_are_valid() -> None:
    """Require a committed ``.claude/settings.json``, when present, to hold well-formed permission lists.

    :return: None.
    """
    path = ROOT / ".claude" / "settings.json"
    if not path.exists():
        return
    settings = json.loads(path.read_text(encoding="utf-8"))
    permissions = settings.get("permissions", {})
    for key, rules in permissions.items():
        assert key in {"allow", "ask", "deny", "defaultMode", "additionalDirectories"}, f"Unknown permissions key: {key}"
        if key in {"allow", "ask", "deny"}:
            bad = [rule for rule in rules if not isinstance(rule, str) or not re.fullmatch(r"\w+(\(.+\))?", rule)]
            assert not bad, f".claude/settings.json: malformed {key} rules: {bad}"
            assert len(rules) == len(set(rules)), f".claude/settings.json: duplicate {key} rules"
