# Setup guide: putting the ai_context method into a project

This guide takes a project, new or existing, from nothing to a working spine. Allow about
an hour for a small project if you fill it in yourself, less if an agent drafts it and you
review. Why the method is shaped this way is in [methodology.md](methodology.md).

## 1. What you get

```
AGENTS.md                      the rules every agent follows (Codex reads this)
CLAUDE.md                      one import line plus Claude Code specifics
.claude/settings.json          Claude Code permission rules, committed
ai_context/
  _context.md                  master index and keyword routing: where agents start
  authorizations.md            the owner's dated, scoped permissions
  conventions/_context.md      cross-cutting rules, and the spine file format
  guides/                      one guide per system
  changelog/                   one file per month: what changed and why
  contracts/                   one file per stored or exchanged format
  plan/                        VISION, ARCHITECTURE, DECISIONS, BUILD_SEQUENCE
  security/REGISTER.md         known and fixed security issues
docs/
  _context.md                  agent-facing index of the human documents
  README.md                    human landing page
  HANDOFF.md                   where the last session stopped (stable name)
  work-tracker.md              status, open questions, task list
tests/docs/test_lazy_spine.py  the test that keeps all of the above in shape
```

## 2. Before you start

- The project is a Git repository (`git init` if not).
- Python 3.10 or later and `pytest` are available to run the spine test. The project itself
  can be in any language: the test only reads Markdown and one JSON file.
- You know the name the rules should use for the person agents answer to (`--owner`). The
  rules read "stop and ask Robert", so use the name you want to see there.

## 3. Install

From this repository:

```bash
python3 install.py /path/to/project --project "Project Name" --owner Robert --dry-run
python3 install.py /path/to/project --project "Project Name" --owner Robert
```

The first command only shows what would be written. The second writes it and then lists
every `TODO(setup)` marker: those are the gaps you fill in below.

**Files that already exist are kept, not overwritten.** The installer prints `kept` for
each. The usual cases:

- **An existing `CLAUDE.md`.** Move its project rules into `AGENTS.md`, then replace it
  with the template's `CLAUDE.md` (copy it from `template/` and replace the placeholders by
  hand). `CLAUDE.md` must start with the line `@AGENTS.md` and must not repeat shared rules.
- **An existing `docs/`.** Your documents stay. The spine test will require every
  top-level `.md` file and every subfolder in `docs/` to be linked from `docs/_context.md`,
  and every subfolder to have its own `_context.md`. For a folder of assets or private
  notes, name it in the frontmatter instead: `generated: [design, private_notes]`.
- **An existing `.claude/settings.json`.** Merge the template's `permissions` lists into
  yours by hand; see [settings-reference.md](settings-reference.md).
- **An existing `.gitignore`.** A short block is appended to it once.

## 4. Fill in `AGENTS.md`

This is the file that matters most: it is loaded into every session in full, so keep it to
rules. Explanations belong in the spine.

| Section | What to do |
|---|---|
| Introduction | Two or three sentences: what the project is, who it is for, how it is packaged. |
| Sync rule block | Leave exactly as it is. It must stay identical to the one in `CLAUDE.md`. |
| General rules | The exact install and test commands, the dependency source, where code and tests go. Commands an agent can copy, not descriptions. |
| Scope boundaries | What is in scope now, what is deferred, and what would reopen it. |
| Uncertainty | Leave as it is. |
| Git and version control | Leave as it is unless your rule about pushing differs. If you change it, change `.claude/settings.json` to match. |
| Contracts | Leave as it is. Delete it, and `ai_context/contracts/`, only if the project truly has no stored or exchanged format. |
| Engineering rules, Security and privacy | Keep the general bullets, add the project's own. |
| ai_context — the knowledge scaffold | Leave as it is. |
| Codex specifics | Leave as it is; add anything that applies only to Codex. |

**Add the project's own hard rule if it has one.** A hard rule is the thing that must never
go wrong in this project. Give it a second-level heading ending in `ABSOLUTE RULE`; the
spine test then makes sure it stays in `AGENTS.md` and is not copied into `CLAUDE.md`.
Examples: Amber has "Database schema: ABSOLUTE RULE" (read the table's contract before
touching it; migrations only). pentest-suite has "Engagement scope: ABSOLUTE RULE" (nothing
is sent to a system that is not in a signed-off scope file). Have few of them: a file where
everything is absolute has no priorities.

## 5. Check `CLAUDE.md`

Nothing to fill in. Add a bullet under "Claude Code specifics" only for something that
applies to Claude Code and not to other agents, and give it a counterpart or a note under
"Codex specifics" in `AGENTS.md`, as the sync rule says.

If the project sits inside a parent workspace that has its own `CLAUDE.md` (Claude Code
also reads `CLAUDE.md` files in parent folders), keep machine and workspace facts there and
project rules here.

## 6. Adjust `.claude/settings.json`

Add your test command to `allow` so the agent is not stopped each time it runs the tests,
and add any command that should always need your confirmation to `ask`. The full
explanation, including what these rules cannot do, is in
[settings-reference.md](settings-reference.md).

## 7. Fill in the spine

Work through the installer's `TODO(setup)` list. In order of value:

1. **`ai_context/conventions/_context.md`**: layout, naming, the test command, what the
   default test suite may never touch. Leave "ai_context upkeep" and "Spine file format".
2. **`ai_context/plan/VISION.md`**: purpose, boundaries, success criteria. Use the owner's
   own words where they exist and mark an agent's interpretation as "Agent's reading".
3. **`ai_context/plan/ARCHITECTURE.md`**: what is built. Plans go in the build sequence.
4. **`ai_context/plan/BUILD_SEQUENCE.md`**: one row per accepted build item, each with a
   permanent label. Mirror the rows in `docs/work-tracker.md`.
5. **`ai_context/plan/DECISIONS.md`**: fill in who decided D1; add the decisions already
   made, each with a number, a date, who decided and why.
6. **`ai_context/guides/`**: for an existing codebase, one guide per system. Each starts
   with a title and a `**Location:**` line naming its code, then: how it works, the
   decisions built in, its limits, how to extend it. Add one line per guide to
   `guides/_context.md` and a keyword routing row to `ai_context/_context.md`.
7. **`ai_context/contracts/`**: one file per table, file format or payload that code
   depends on: owner, location, every field with type and optionality, sensitive fields,
   invariants.
8. **`ai_context/authorizations.md`**: the permissions the owner has actually given, each
   dated, quoted and scoped. Do not write down permissions that were never given.
9. **`ai_context/security/REGISTER.md`**: known weaknesses, if any.
10. **`docs/HANDOFF.md`** and **`docs/work-tracker.md`**: the real current state.

For an existing codebase it is reasonable to have an agent draft steps 1 to 7 from the code
and Git history. Say so in the changelog and review what it wrote: a drafted guide that
states a guess as a fact is worse than no guide.

## 8. Verify

```bash
python -m pytest tests/docs -q
python3 /path/to/ai-context-kit/install.py /path/to/project --todo
```

The test must pass and the second command should report no markers left. Typical first
failures and their fixes:

| Failure | Fix |
|---|---|
| `Not indexed: docs/x.md` | Add a one-line link to it in `docs/_context.md`. |
| `Add a _context.md ... to: [docs/design]` | Add one, or put `generated: [design]` in the parent's frontmatter. |
| `... is 240 characters` | Shorten the index line; move detail into the linked file. |
| `Broken links` | Fix the path. Links are relative to the file that holds them. |
| `The sync-rule blocks differ` | Copy the block from `AGENTS.md` into `CLAUDE.md` exactly. |

## 9. Commit

Stage explicit paths, as the Git rule says:

```bash
git status
git add AGENTS.md CLAUDE.md .claude/settings.json .gitignore ai_context docs tests/docs
git commit -m "Add the ai_context spine"
```

## 10. The first session

Start the agent in the project and ask it to read `docs/HANDOFF.md`. From then on the
routine is:

- **Start of a session:** handoff → `ai_context/_context.md` → the guide for the system
  concerned → its code.
- **During:** the Uncertainty rule. One full question at a time for anything unclear or
  consequential; obvious low-risk choices are made and recorded for veto.
- **End of each slice:** tests, the system's guide, a changelog entry, the build sequence
  and tracker, then a local commit.
- **When you give a permission in chat:** the agent adds it to `authorizations.md` in the
  same session, quoting you.
- **End of a session:** the agent replaces `docs/HANDOFF.md`.

## 11. Keeping it healthy

- Run `tests/docs` with the rest of the test suite. It is the only thing that stops the
  indexes from decaying.
- When the kit's spine test improves, copy `template/tests/docs/test_lazy_spine.py` over
  the project's copy. It is the one file meant to be identical everywhere.
- Watch the size of `AGENTS.md` and of the changelog. When `AGENTS.md` grows past a few
  hundred lines, move explanation into a guide and leave the rule. Changelog entries are
  about five bullets.
- Review `authorizations.md` now and then: grants marked "Ends: unknown" should be
  confirmed or closed.

## Checklist

- [ ] `install.py` run; `kept` files compared with the template
- [ ] `AGENTS.md` filled in; own hard rule added if there is one
- [ ] `CLAUDE.md` starts with `@AGENTS.md`
- [ ] `.claude/settings.json` has the test command; personal settings are ignored by Git
- [ ] Conventions, vision, architecture, build sequence, decisions filled in
- [ ] A guide per existing system, each with a `**Location:**` line and a routing row
- [ ] Contracts for the formats code depends on
- [ ] Only real, quoted grants in `authorizations.md`
- [ ] `HANDOFF.md` and the tracker describe today
- [ ] `pytest tests/docs` passes; `install.py --todo` reports nothing
- [ ] Committed with explicit paths
