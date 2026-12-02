"""Tests of the installer and of the template it installs."""

import importlib.util
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("install", ROOT / "install.py")
install = importlib.util.module_from_spec(spec)
spec.loader.exec_module(install)

ARGS = ["--project", "Demo Project", "--owner", "Dana", "--date", "2026-03-09"]


def _installed_files(target: Path) -> list[Path]:
    """List the files below a folder.

    :param target: Folder to walk.
    :return: Sorted file paths.
    """
    return sorted(p for p in target.rglob("*") if p.is_file())


def test_install_writes_a_spine_that_passes_its_own_test(tmp_path: Path) -> None:
    """Install into an empty folder and run the installed spine test there.

    :param tmp_path: Empty project folder.
    :return: None.
    """
    assert install.main([str(tmp_path), *ARGS]) == 0
    assert (tmp_path / "ai_context" / "changelog" / "2026-03.md").exists()
    leftovers = [str(p) for p in _installed_files(tmp_path) if "{{" in p.read_text(encoding="utf-8") or "__MONTH__" in p.name]
    assert not leftovers, f"Unreplaced placeholders in: {leftovers}"
    agents = (tmp_path / "AGENTS.md").read_text(encoding="utf-8")
    assert "Demo Project" in agents and "ask Dana" in agents
    assert "March 2026" in (tmp_path / "ai_context" / "changelog" / "2026-03.md").read_text(encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/docs"],
        cwd=tmp_path, capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_existing_files_are_kept_unless_forced(tmp_path: Path) -> None:
    """Keep a file that exists, and overwrite it only with ``--force``.

    :param tmp_path: Project folder.
    :return: None.
    """
    (tmp_path / "CLAUDE.md").write_text("mine\n", encoding="utf-8")
    install.main([str(tmp_path), *ARGS])
    assert (tmp_path / "CLAUDE.md").read_text(encoding="utf-8") == "mine\n"
    install.main([str(tmp_path), *ARGS, "--force"])
    assert (tmp_path / "CLAUDE.md").read_text(encoding="utf-8").startswith("@AGENTS.md")


def test_gitignore_block_is_appended_once(tmp_path: Path) -> None:
    """Append the ignore block to an existing file exactly once.

    :param tmp_path: Project folder.
    :return: None.
    """
    (tmp_path / ".gitignore").write_text("node_modules/\n", encoding="utf-8")
    install.main([str(tmp_path), *ARGS])
    install.main([str(tmp_path), *ARGS])
    text = (tmp_path / ".gitignore").read_text(encoding="utf-8")
    assert text.startswith("node_modules/\n")
    assert text.count(install.GITIGNORE_MARK) == 1
    assert "/.claude/settings.local.json" in text
    assert "/.claude/\n" not in text, "the shared settings file must stay committable"


def test_dry_run_writes_nothing(tmp_path: Path) -> None:
    """Write nothing with ``--dry-run``.

    :param tmp_path: Project folder.
    :return: None.
    """
    install.main([str(tmp_path), *ARGS, "--dry-run"])
    assert not _installed_files(tmp_path)


def test_todo_markers_are_listed(tmp_path: Path, capsys) -> None:
    """List the setup markers of a fresh install and none once they are gone.

    :param tmp_path: Project folder.
    :param capsys: Pytest output capture.
    :return: None.
    """
    install.main([str(tmp_path), *ARGS])
    found = install.todos(tmp_path)
    assert any(line.startswith("AGENTS.md:") for line in found)
    for path in _installed_files(tmp_path):
        if path.suffix == ".md":
            path.write_text(path.read_text(encoding="utf-8").replace(install.TODO_MARK, "done"), encoding="utf-8")
    assert install.todos(tmp_path) == []
    capsys.readouterr()
    assert install.main([str(tmp_path), "--todo"]) == 0
    assert f"No {install.TODO_MARK} markers left" in capsys.readouterr().out


def test_this_repository_uses_the_template_spine_test() -> None:
    """Keep this repository's spine test identical to the template's.

    :return: None.
    """
    own = (ROOT / "tests" / "docs" / "test_lazy_spine.py").read_bytes()
    template = (ROOT / "template" / "tests" / "docs" / "test_lazy_spine.py").read_bytes()
    assert own == template, "Copy template/tests/docs/test_lazy_spine.py over tests/docs/test_lazy_spine.py"


def test_template_names_no_particular_project() -> None:
    """Keep project-specific and person-specific words out of the template.

    :return: None.
    """
    banned = ("Robert", "Amber", "amber", "pentest", "Firefly", "ff_admin")
    hits = [
        f"{path.relative_to(ROOT)}: {word}"
        for path in _installed_files(ROOT / "template")
        if "__pycache__" not in path.parts
        for word in banned
        if word in path.read_text(encoding="utf-8")
    ]
    assert not hits, "\n".join(hits)
