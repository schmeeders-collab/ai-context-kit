# Architecture

What is built as of 2026-12-02.

## Components

```
install.py                 copies template/ into a project, fills placeholders, lists TODOs
template/                  exactly what a project receives
  AGENTS.md, CLAUDE.md     shared rules and the Claude Code import
  .claude/settings.json    committed Claude Code permission rules
  ai_context/              the agent knowledge spine (indexes plus starter files)
  docs/                    human documents: README, HANDOFF, work tracker
  tests/docs/test_lazy_spine.py   the test that keeps all of it in shape
docs/                      setup guide, methodology, settings reference
tests/test_install.py      installs into a temporary folder and runs the installed test
```

This repository uses its own method: its `AGENTS.md`, `ai_context/` and `docs/` came from
installing the template into itself.

## Boundaries

- `install.py` and the spine test use the standard library only (pytest to run the test).
- The spine test reads Markdown and `.claude/settings.json`. It never imports project code.
- The installer never overwrites without `--force` and never merges.

## Extension seams

- More placeholders: [`../contracts/placeholders.md`](../contracts/placeholders.md).
- Variants of the template (for example without `contracts/`) do not exist. A project
  deletes what it does not need and removes the index row.
