# Decisions

Durable decisions, newest first. Each has a permanent number (D1, D2, ...) that is never
reused. Each says who decided: Robert (his words quoted) or an agent (then it is an agent
decision for Robert's veto, never his approval).

## 2026-12-02 — D3: the repository goes to GitHub (Robert's decision)

- **Robert:** "We should set this new repo up in our github as well".
- **What.** Remote `origin` is `git@github.com:schmeeders-collab/ai-context-kit.git`, the
  account that holds Amber and pentest-suite.
- **Agent's choice for his veto:** the repository should be created private.

## 2026-12-02 — D2: how the template differs from Amber (agent decisions for Robert's veto)

Robert asked for the method "identical in general structure to ../amber". The agent kept the
structure and made these choices, any of which he can veto:

- **Neutral folder names.** `plan/` for Amber's `pilot/`, `contracts/` for `database/`,
  `docs/work-tracker.md` for `docs/pilot-work-tracker.md`. A project without a pilot or a
  database still has a plan and formats.
- **Settings are committed.** He asked for "the json settings". Amber ignores `/.claude/`
  and has no committed command rules (its D26). The template commits
  `.claude/settings.json` and ignores only the personal files.
- **Amber's general rules are carried over word for word** where they do not depend on
  Amber: the sync rule, Uncertainty, Git, the spine rules, the authorizations preamble, the
  changelog format, the spine file format.
- **Amber's project rules are left out:** docstring and import rules, the architecture
  test, scheduled work, licensing, the reference to ChatbotLLM.
- **One spine test file,** generic, combining Amber's `test_lazy_spine.py` and
  `test_documentation_index.py`.
- **No merge and no upgrade tool** in the installer.

## 2026-12-02 — D1: the ai_context spine is this project's agent record

- **Robert:** "the full ai_context setup for both this project and the general setup repo".
- **What.** This repository installs its own template into itself and fills it in.

## Open decisions

- Whether Amber's docstring rule and architecture test should become an optional part of
  the template for Python projects.
