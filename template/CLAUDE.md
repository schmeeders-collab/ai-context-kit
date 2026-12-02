@AGENTS.md

<!-- sync-rule:start -->
## Keeping AGENTS.md and CLAUDE.md in sync: ABSOLUTE RULE

Codex reads `AGENTS.md`. Claude Code reads `CLAUDE.md`, which imports `AGENTS.md` on its
first line (`@AGENTS.md`). Both files must be maintained together:

- Shared rules live in `AGENTS.md` only. Never copy them into `CLAUDE.md`.
- `CLAUDE.md` holds only the import line, this block, and Claude Code specifics.
  `AGENTS.md` ends with the matching Codex specifics.
- Whenever you change either file, review the other in the same change and update it so the
  two agree. A tool-specific rule added to one side gets its counterpart on the other side,
  or a note saying why none is needed.
- This block is identical in both files. `tests/docs/test_lazy_spine.py` fails if they
  differ, if `CLAUDE.md` stops importing `AGENTS.md`, or if either file is missing.
<!-- sync-rule:end -->

## Claude Code specifics

- Every shared rule is in `AGENTS.md`, imported above. Do not add project rules here.
- `.claude/settings.json` is committed and shared. It makes Claude Code ask before the Git
  commands the rules restrict and refuses reads of secret files. It is a backstop: the rules
  in `AGENTS.md` are the boundary. `.claude/settings.local.json` and `.claude/launch.json`
  are personal and stay untracked.
- Claude Code's own memory notes are a convenience, not the record. A permission {{OWNER}}
  gives is written to [`ai_context/authorizations.md`](ai_context/authorizations.md) in the
  same session, so that Codex and later sessions see it too.
- Before starting, check `git status` for work in progress from another agent, and do not
  start while one is working here.
