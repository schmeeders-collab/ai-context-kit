# ai-context-kit — Agent Instructions

ai-context-kit is Robert's reusable setup for the `ai_context` method: the agent instruction
files, the knowledge spine, the Claude Code settings and the test that keeps them in shape.
It holds a `template/` that `install.py` copies into any project, and the documents that
explain how to adopt it. The method was first built in Amber (`~/projects/amber`).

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

## General rules

- Python 3.10 or later, standard library only, for `install.py` and the spine test.
- Tests need `pytest` in the project `.venv`: `python3 -m venv .venv`, then
  `.venv/bin/python -m pip install pytest`. Run: `.venv/bin/python -m pytest`.
- There is no package and no dependency file: `install.py` is one script and must stay
  runnable with a bare `python3`.
- **The template is the product.** A change under `template/` changes every project that
  installs it afterwards. Nothing under `template/` may name a particular project, person,
  machine or path; use the placeholders in
  [`ai_context/contracts/placeholders.md`](ai_context/contracts/placeholders.md).
- `tests/docs/test_lazy_spine.py` is a byte-for-byte copy of
  `template/tests/docs/test_lazy_spine.py`. Change the template's copy, then copy it over.

## Scope boundaries

- In scope: the template, the installer, the documents on adopting the method.
- Never change another repository from here. Installing into a project is something Robert
  asks for, for that project. Amber's own spine is read-only reference from this repository.
- Follow the current build sequence and tracker. Historical entries do not authorize new
  scope or resuming paused work.

## Uncertainty: ABSOLUTE RULE

Never guess, and never fill a gap with a plausible assumption. When something a task needs
cannot be verified from the code, the contracts, `ai_context/` or the running system:

- If the evidence is unclear or the choice is consequential (data, cost, security, what is
  shared with an outside service, scope, anything hard to undo), stop and ask Robert. Ask
  one question per message, and ask it in full.
- If the answer is obvious and low-risk, decide, build, and record it as an agent decision
  for Robert's veto (changelog entry; `ai_context/plan/DECISIONS.md` when it is durable).
  Do not ask about a question that is already clear.
- Never present an assumption as a fact. Say what was verified and what was not. An agent
  assessment is never Robert's approval.

## Git and version control: ABSOLUTE RULES

- Commit locally after each completed, verified slice, with a descriptive message. Stage
  explicit paths only (never `git add -A` or `git add .`) and run `git status` before every
  commit. Leave files you did not change alone, including untracked ones.
- Push ONLY when Robert literally says "please push" in that message. One push per
  request: an earlier "please push" never covers a later push.
- Never, unless Robert asks for that exact action in that message: `git fetch`,
  `git pull` or any change to a remote; rewriting history (`rebase`, `reset --hard`,
  `--force`, amending a pushed commit); `git stash`, `git reset` or switching branches;
  opening a pull request.
- More than one agent may work on this repository. Never work in it while another agent is
  working in it. If you find changes you did not make, leave them alone and ask.
- These rules are the boundary. `.claude/settings.json` makes Claude Code ask before the
  same commands; that is a backstop, not a replacement for the rules.

## Contracts: ABSOLUTE RULE

Before writing code that reads or writes a stored or exchanged format (a database table, a
file format, an API or message payload), read its contract under
[`ai_context/contracts/`](ai_context/contracts/_context.md). Never assume field names,
types, optionality, relationships or which fields are sensitive. If the format has no
contract file, read the code that defines it and its guide and add the contract in the same
slice; if ownership or meaning is still unclear, stop and ask. What an agent may touch (which
databases, services, accounts) is recorded in
[`ai_context/authorizations.md`](ai_context/authorizations.md).

## Engineering rules

- Work in small vertical slices. Finish the component, its focused tests, its guide and its
  changelog entry before starting the next component.
- Every capability needs success, failure and boundary tests. Outside services are tested
  with fakes; tests that reach a live service are opt-in and never run in the default suite.
- Default documentation to Markdown.
- Keep Robert's manual testing concise: one command, three representative cases, about
  five minutes, with clear expected outcomes. Agents own the exhaustive checks. A short
  spot-check is not an independent quality gate and does not change a default.
- A new rule in the template needs a reason a stranger to Amber would accept, written into
  [`docs/methodology.md`](docs/methodology.md) in the same change.
- Whatever the spine test enforces must be stated in the template's
  `ai_context/conventions/_context.md`, and the other way round.

## Security and privacy

- Secrets belong in environment variables or a protected secret store. Never commit real
  values, and never print or log them.
- Never log credentials, personal data or proprietary content by default. Log identifiers,
  status, timing and bounded error metadata instead.
- Apply least privilege, fail closed on authorization errors, and validate paths before
  filesystem access.
- The template's `.claude/settings.json` is copied into other projects: never loosen it
  (move a rule from `deny` or `ask` to `allow`) without Robert's decision.

## ai_context — the knowledge scaffold

Deeper guidance lives in [`ai_context/`](ai_context/_context.md). It is the index scaffold
for agents: system guides, change history, conventions, contracts, the plan, Robert's
dated authorizations and the security register.

Rules for using it:

1. **Start at `ai_context/_context.md`**: it indexes everything below it.
2. Every subfolder has a `_context.md` declaring what that scaffold teaches. Read it before
   using the folder's contents; keep it accurate when you change them.
3. **After any meaningful change to the project, record it** in `ai_context/changelog/`
   (see its `_context.md` for the entry format).
4. When you build or significantly alter a system, create or update its guide in
   `ai_context/guides/`.
5. Vision, architecture, decisions and build order live under `ai_context/plan/`. Read its
   `_context.md` before planning work and keep status current.
6. Human-readable documents live under `docs/`. Start documentation work at
   `docs/_context.md`, and update its index whenever a document is added, renamed, removed
   or materially changes scope.
7. Every accepted future build item gets a named slice or deferred gate in
   `ai_context/plan/BUILD_SEQUENCE.md`, with status and a link to its instructions, and the
   matching task in `docs/work-tracker.md`. Use identical labels in every document and
   never reuse or renumber a label.
8. Robert's dated, scoped permissions live in
   [`ai_context/authorizations.md`](ai_context/authorizations.md), not in conventions or
   chat memory. Check it before relying on a grant, never stretch a grant beyond its scope,
   and add a grant there in the session it is given, quoting Robert.
9. Known and fixed security issues are recorded in
   [`ai_context/security/REGISTER.md`](ai_context/security/REGISTER.md). Add a row when an
   issue is found and update it when fixed. Never record a secret value.
10. Keep the spine cheap to read: an index entry in a `_context.md` is one line of at most
    200 characters (the link plus what the file teaches). Status goes in the build sequence
    and tracker, detail in the target file. Every `_context.md` starts with frontmatter and
    the three header lines; the format is in
    [`ai_context/conventions/_context.md`](ai_context/conventions/_context.md) and
    `tests/docs/test_lazy_spine.py` enforces it.
11. The restart point for a new conversation is [`docs/HANDOFF.md`](docs/HANDOFF.md). It has
    a stable name: replace its content at each handoff (Git keeps the old versions) and
    never create a dated handoff file.

## Codex specifics

- Codex reads this file directly. It does not read `.claude/settings.json`, so the rules
  above are its only boundary; anything an agent must know belongs in this file or the spine.
- Before starting, check `git status` for work in progress from a Claude Code session, and
  do not start while one is working here.
- `.codex-remote-attachments/` and `/.agents/` are local and stay untracked.
