# The ai_context method: what it is and why

## The problem

An AI coding agent starts every conversation with no memory of the project. Whatever it
needs to know it must read, and reading costs context: an agent that loads everything
understands nothing well, and an agent that loads nothing guesses. The method gives the
agent a small set of rules it always reads and an index from which it loads only what the
task needs. In Amber this index is called the "lazy spine".

## Three layers

| Layer | Where | Read | Holds |
|---|---|---|---|
| Rules | `AGENTS.md` (imported by `CLAUDE.md`) | Always, in full | What must and must not be done. Short. |
| Knowledge | `ai_context/` | On demand, through the index | How things work, why, what was decided, what is allowed |
| Human documents | `docs/` | On demand | What a person needs: how to use it, where work stands |

A fourth piece, `tests/docs/test_lazy_spine.py`, is what makes the first three last.
Documentation conventions that nothing enforces decay within weeks.

## How an agent moves through it

1. `docs/HANDOFF.md`: where the last session stopped.
2. `ai_context/_context.md`: the master index and the keyword routing table ("if the task
   mentions X, read Y first").
3. The `_context.md` of the folder concerned: three lines saying what it teaches, when to
   read it, when to write to it, then one line per file.
4. The one guide or contract the task needs, then the code.

Each step is small. Nothing is loaded "in case".

## Where each kind of thing goes

| When this happens | Write it here |
|---|---|
| A rule every agent must follow is decided | `AGENTS.md` |
| A rule about layout, naming or testing is decided | `ai_context/conventions/_context.md` |
| A system is built or significantly changed | Its guide in `ai_context/guides/` |
| A stored or exchanged format is added or changed | Its contract in `ai_context/contracts/` |
| Any meaningful change is completed | An entry in `ai_context/changelog/YYYY-MM.md` |
| A durable decision is made | `ai_context/plan/DECISIONS.md`, with a D-number |
| A build item is accepted, started or finished | `ai_context/plan/BUILD_SEQUENCE.md` and `docs/work-tracker.md` |
| The owner gives a permission in chat | `ai_context/authorizations.md`, quoted, the same session |
| A security issue is found or fixed | `ai_context/security/REGISTER.md` |
| A session ends | `docs/HANDOFF.md`, replaced |
| Something for a person is written | `docs/`, and a line in `docs/_context.md` |

## The rules and the reason for each

**`AGENTS.md` holds the shared rules; `CLAUDE.md` imports it.** Codex reads `AGENTS.md`,
Claude Code reads `CLAUDE.md`. Two copies of the rules drift apart; one copy and one import
line cannot. The sync block is repeated in both so that an agent editing either file is told
about the other, and the test compares the two blocks.

**Uncertainty: never guess.** An agent's plausible assumption looks exactly like a fact once
it is written into code or a guide. The rule splits the cases: unclear or consequential,
stop and ask one full question; obvious and low-risk, decide and record it for veto. Both
halves matter. Without the second, the agent asks about everything and the owner stops
reading the questions.

**An agent decision is never the owner's approval.** Decisions and changelog entries say
who decided. Where the agent interprets the owner's words, it writes "Agent's reading, not
his words". Months later this is the only way to tell what was actually approved.

**Git: commit locally per slice, push only on the literal request.** Local commits are
cheap checkpoints and are easy to undo. A push is visible to others and is the owner's act.
Explicit paths when staging, because more than one agent may have files in the working
tree. One push per request, so that a permission given on Monday is not used on Thursday.

**Contracts: read the format's contract before touching it.** Field names and types are
where a confident guess does the most damage. A contract is short, lives next to the other
contracts, and is updated in the same slice as the code.

**Authorizations are not rules.** A permission has a date, a scope and usually an end; a
rule is permanent. Kept together, old permissions turn into rules nobody decided. Kept
apart, in one file with the owner's words quoted, a later session can see exactly what was
allowed. Agent memory and chat history are not the record: the next agent, or a different
tool, does not have them.

**Every folder has a `_context.md` with Teaches, Read when, Write when.** "Read when" lets
an agent decide not to open a folder. "Write when" tells it what it owes the folder after a
change. This file is direction, not documentation.

**An index entry is one line of at most 200 characters, and holds no status.** Indexes are
read most often, so they must stay the cheapest thing to read. Status changes daily and an
index that carries it is always partly wrong; status lives in the build sequence and the
tracker only.

**Every guide names its code location.** A guide that cannot be matched to code cannot be
checked against it.

**One handoff file with a stable name.** Dated handoff files pile up and an agent cannot
tell which is current. `docs/HANDOFF.md` is replaced each time; Git keeps the old ones.

**Changelog entries are short and say why.** Git records what changed. The changelog
records the reason, what was not done, and what was not verified. Without a length rule it
grows without limit: Amber's monthly files ran to several thousand lines before it adopted
the five-bullet rule in November 2026.

**Permanent labels.** Slice labels, decision numbers and security IDs are never reused or
renumbered, because other documents and commit messages point at them.

**Settings are a backstop, not the boundary.** The committed Claude Code settings ask for
confirmation before the commands the rules restrict. They help when an agent forgets a
rule; they do not replace it, and other tools do not read them.

## What it costs

- Each slice ends with a few minutes of writing: guide, changelog, tracker.
- `AGENTS.md` is read in full in every session, so each line in it has a standing cost.
- The spine is only as true as its last update. The test checks structure and links; it
  cannot check that a guide is right. Reviewing what agents write there remains the owner's
  job.

## Where Amber differs from the template

The template is Amber's structure with Amber's project content removed:

| Template | Amber |
|---|---|
| `ai_context/plan/` | `ai_context/pilot/` |
| `ai_context/contracts/` (any format) | `ai_context/database/` (table contracts) |
| `docs/work-tracker.md` | `docs/pilot-work-tracker.md` |
| `.claude/settings.json` committed | `/.claude/` ignored; no committed command rules |
| One generic spine test | `test_lazy_spine.py` plus `test_documentation_index.py`, naming Amber's three hard rules |
| No project rules | Docstring and import rules with an architecture test, scheduled-work policy, licensing deferral |

A new project should start from the template and add its own rules as they are decided,
not copy Amber's.
