# ai-context-kit

A reusable setup for the `ai_context` method: a small set of rules every AI coding agent
reads, a knowledge base it loads on demand, and a test that keeps both in shape. Built from
the structure that grew in the Amber project.

## Quick start

```bash
python3 install.py /path/to/project --project "Project Name" --owner Robert
```

This writes `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json`, `ai_context/`, `docs/` and
`tests/docs/test_lazy_spine.py` into the project, keeps any file that already exists, and
lists the `TODO(setup)` gaps to fill in. Then follow the
[setup guide](docs/setup-guide.md).

## What is here

- `install.py`: the installer (standard library only).
- `template/`: exactly what a project receives.
- [`docs/setup-guide.md`](docs/setup-guide.md): step-by-step adoption, with a checklist.
- [`docs/methodology.md`](docs/methodology.md): what the method is and the reason for each rule.
- [`docs/settings-reference.md`](docs/settings-reference.md): the Claude Code JSON settings.

This repository uses the method itself: agents start at [`AGENTS.md`](AGENTS.md) and
[`ai_context/_context.md`](ai_context/_context.md).

## Tests

```bash
python3 -m venv .venv
.venv/bin/python -m pip install pytest
.venv/bin/python -m pytest
```
