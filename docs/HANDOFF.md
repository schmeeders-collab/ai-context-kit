# Handoff

Written by Claude (Fable 5.2) on 2026-12-02 (Wednesday). This file is the single restart
entry point. It has a stable name: replace its content at each handoff. Earlier handoffs are
in Git history.

Where things are kept:

- **Rules:** `AGENTS.md` (`CLAUDE.md` imports it).
- **What is built, per slice:** the [tracker](work-tracker.md). Labels and plan:
  [`BUILD_SEQUENCE.md`](../ai_context/plan/BUILD_SEQUENCE.md).
- **Decisions:** [`DECISIONS.md`](../ai_context/plan/DECISIONS.md) (D1, D2).
- **Robert's permissions:** [`authorizations.md`](../ai_context/authorizations.md).
- **Why each change was made:** the [December changelog](../ai_context/changelog/2026-12.md).

## 0. Latest, read this first (2026-12-02)

First run `git status` and `git log --oneline -8`.

**Where the work is:** day one. Template, installer, spine test and the three documents are
built and tested by the agent. The template was installed into `~/projects/pentest-suite`
and into this repository. Robert has not reviewed any of it.

**Committed, not pushed:** the first commit on `main` holds everything. `origin` is set to
`git@github.com:schmeeders-collab/ai-context-kit.git` (D3), but that repository does not
exist on GitHub yet: there is no `gh` command or API token on this machine.

**Waiting on Robert:**

1. Create the empty private repository `ai-context-kit` under `schmeeders-collab` on
   GitHub (no README, no licence, no `.gitignore`), then say "please push".
2. Veto or keep the agent's choices in D2 (neutral folder names, committed settings, which
   Amber rules were carried over).

**Not verified:** the description of Claude Code's settings behaviour in
[settings-reference.md](settings-reference.md) against the current documentation.
