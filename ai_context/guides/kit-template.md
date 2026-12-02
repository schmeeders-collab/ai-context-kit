# The template

**Location:** `template/`.

Exactly what a project receives. Human explanation of every file:
[`docs/setup-guide.md`](../../docs/setup-guide.md).

## Fixed parts and filled-in parts

| File | Fixed (do not vary per project) | Filled in per project |
|---|---|---|
| `AGENTS.md` | Sync block, Uncertainty, Git, Contracts, the eleven spine rules, Codex specifics | Introduction, general rules, scope boundaries, own engineering and security rules, own hard rules |
| `CLAUDE.md` | Everything | Extra Claude Code specifics, if any |
| `.claude/settings.json` | Git `ask` rules, `git add -A` and secret-file `deny` rules | The test command under `allow`; project-specific `ask` and `deny` rules |
| `ai_context/_context.md` | Layout, start-here list, index table | Keyword routing rows |
| `ai_context/conventions/_context.md` | "ai_context upkeep" and "Spine file format" | Layout, naming, testing |
| `ai_context/*/_context.md` | Frontmatter and the three header lines | Index entries |
| `ai_context/plan/*` | Label and status vocabulary, decision numbering | All content |
| `docs/*` | `HANDOFF.md` and `work-tracker.md` names and section layout | All content |
| `tests/docs/test_lazy_spine.py` | Everything | Nothing |

## Rules for changing it

- Nothing project-specific or person-specific. Write `{{OWNER}}`, not a name.
- Every gap a project must fill carries the marker `TODO(setup)` so the installer can list it.
- The installed result must pass its own spine test with the markers still in it:
  `tests/test_install.py` checks this.
- Template Markdown is outside this repository's spine roots, so this repository's spine
  test does not check its links. The install test does, on the installed copy.

## How it differs from Amber's spine

- `plan/` is Amber's `pilot/`; `contracts/` is Amber's `database/` (widened from tables to
  any stored or exchanged format); `docs/work-tracker.md` is `docs/pilot-work-tracker.md`.
- `.claude/settings.json` is committed here. Amber ignores `/.claude/` (its decision D26).
- Amber's `index-notes.md` files are history of its own clean-up and have no counterpart.
- Amber's project rules (docstrings, architecture test, scheduled work) are not in the
  template. A project adds its own.
