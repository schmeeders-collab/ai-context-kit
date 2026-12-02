---
name: guides
description: One guide per part of the kit, covering how it works, why it is shaped that way and how to extend it safely.
type: index
---

# guides: per-system guides

**Teaches:** how each part of ai-context-kit works, why it is shaped the way it is, and how
to change it safely. One guide per part, named `kit-<part>.md`.

**Read when:** you are about to work on a part. Read its guide before its code.

**Write when:** you build a new part (create its guide) or significantly change an existing
one (update its guide in the same session as the change).

Each guide starts with a `**Location:**` line naming its code. This index holds one line per
guide: what it teaches, never status. Current status is in the
[build sequence](../plan/BUILD_SEQUENCE.md) and the [tracker](../../docs/work-tracker.md).

## Guides

- [`kit-installer.md`](kit-installer.md): `install.py`: what it copies, what it never overwrites, placeholders, the `.gitignore` block, `--todo`.
- [`kit-spine-test.md`](kit-spine-test.md): the spine test: each rule it enforces, how folders are skipped, why two copies exist.
- [`kit-template.md`](kit-template.md): the template: what each file is for, which parts are fixed and which a project fills in.
