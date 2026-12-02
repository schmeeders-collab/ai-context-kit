---
name: conventions
description: Cross-cutting rules for layout, naming, testing and the spine file format.
type: reference
---

# conventions: cross-cutting rules

**Teaches:** the rules that apply across every system in ai-context-kit: repository layout,
naming, testing and how the spine itself is kept.

**Read when:** starting any task that creates files, names things or adds tests.

**Write when:** a new cross-cutting rule is decided (add it here, do not bury it in a system
guide).

## Current conventions

### Layout and naming
- `install.py`: the installer, one file at the repository root.
- `template/`: exactly what a project receives. Its folder layout is the installed layout.
- `ai_context/`, `docs/`, `AGENTS.md`, `CLAUDE.md`, `.claude/`: this repository's own spine,
  made by installing the template into itself and filling it in.
- A template file name containing `__MONTH__` is renamed at install time.
- Python follows Amber's docstring style: a module docstring, and Sphinx `:param:` and
  `:return:` fields on every function.

### Testing and environment
- `.venv/bin/python -m pytest`. `tests/test_install.py` installs the template into a
  temporary folder and runs the installed spine test there.
- Tests write only inside pytest's temporary folders, never into another repository.
- Every new capability lands with tests. Run the tests before declaring work done.

### Permissions and deferrals
- Robert's dated, scoped permissions are not conventions. They live in
  [`../authorizations.md`](../authorizations.md); check there before relying on one.

### Subtask commits
- Commit the completed, verified work before beginning a new subtask. Keep the guide,
  tracker and changelog changes with that slice. Report the commit when moving on.

### ai_context upkeep
- Meaningful change ⇒ changelog entry (`changelog/`). New or changed system ⇒ guide
  (`guides/`). New subfolder ⇒ `_context.md` plus an index row in `ai_context/_context.md`.
- New or changed format ⇒ contract (`contracts/`). Durable decision ⇒ `plan/DECISIONS.md`.
- A permission Robert gives ⇒ a row in `ai_context/authorizations.md` in the same
  session. A security issue found or fixed ⇒ a row in `ai_context/security/REGISTER.md`.

### Spine file format
Every folder under `ai_context/` and `docs/` has a `_context.md` that starts with
frontmatter and then three header lines:

```
---
name: <folder name>
description: <one line: what an agent finds here>
type: index | reference | guide | register | log
generated: [subfolder, ...]   # optional: asset-only or local-only subfolders the spine test skips
---

# <folder>: <short title>

**Teaches:** what an agent can learn here.
**Read when:** the situations that call for it.
**Write when:** the changes that require updating it.
```

- Every Markdown file and subfolder in the folder is linked from its `_context.md`.
- An index entry (a `- ` bullet or table row holding a link) is one line of at most 200
  characters with no continuation line: the link plus what the file teaches. Status goes in
  `plan/BUILD_SEQUENCE.md` and the tracker, detail in the target file, never in the index.
- No `status` field in frontmatter.
- Every guide in `guides/` has a `**Location:**` line under its title naming its code.
- Relative links must resolve. The handoff is always `docs/HANDOFF.md`; never link or create
  a dated handoff file.
- `AGENTS.md` holds the shared rules; `CLAUDE.md` imports it. Their sync-rule blocks are
  identical.
- `tests/docs/test_lazy_spine.py` enforces all of the above.
