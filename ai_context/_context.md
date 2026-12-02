---
name: ai_context
description: Master index of the agent knowledge spine, covering guides, change history, rules, contracts, plans, grants and security.
type: index
---

# ai_context: master index

**Teaches:** where to find current architecture, guides, rules, contracts, plans,
permissions and history. Start with the current plan; dated history is reference, not
permission to work.

**Read when:** at the start of every task, before searching the codebase.

**Write when:** a subfolder or root file is added, renamed or removed, or a new topic needs
a routing row.

## Start here

- [Handoff](../docs/HANDOFF.md): the single restart entry point for a new conversation.
- [Build sequence](plan/BUILD_SEQUENCE.md): slice labels, scope, status and deferred gates.
- [Work tracker](../docs/work-tracker.md): current status, open questions and the ordered task list.
- [Authorizations](authorizations.md): Robert's dated, scoped permissions. Check before relying on one.
- [Human documentation index](../docs/_context.md): the documents written for people.

## Index

| Scaffold | Teaches |
|---|---|
| [`guides/`](guides/_context.md) | How each system works and how to extend it (one guide per system). |
| [`changelog/`](changelog/_context.md) | The running record of meaningful changes and why they were made. |
| [`conventions/`](conventions/_context.md) | Cross-cutting rules: layout, naming, testing, spine file format. |
| [`contracts/`](contracts/_context.md) | Rules for stored and exchanged formats and the per-format contract files. |
| [`plan/`](plan/_context.md) | Vision, architecture, decisions and build order. |
| [`security/`](security/_context.md) | Register of known and fixed security issues. |
| [`authorizations.md`](authorizations.md) | Robert's dated grants, each with scope and end. |

## Keyword routing

If the task mentions the words on the left, read the file on the right first.

| Task mentions | Go to |
|---|---|
| installer, `install.py`, placeholders, `--todo` | [kit-installer](guides/kit-installer.md), [placeholders](contracts/placeholders.md) |
| template, what a project receives, `TODO(setup)` | [kit-template](guides/kit-template.md) |
| spine test, `test_lazy_spine.py`, what is enforced | [kit-spine-test](guides/kit-spine-test.md) |
| adopting the method in a project | [setup guide](../docs/setup-guide.md) |
| why a rule exists | [methodology](../docs/methodology.md) |
| Claude Code settings, permission rules | [settings reference](../docs/settings-reference.md) |
| handoff, resume, where to pick up | [HANDOFF](../docs/HANDOFF.md) |
| slice labels, status, scope | [BUILD_SEQUENCE](plan/BUILD_SEQUENCE.md), [tracker](../docs/work-tracker.md) |
| decisions, D-numbers | [DECISIONS](plan/DECISIONS.md) |
| permissions, grants, what an agent may do | [authorizations](authorizations.md) |
| security issue, vulnerability | [security register](security/REGISTER.md) |
| file formats, tables, payloads | [contracts](contracts/_context.md) |

## Growing the scaffold

- New subfolder: add a `_context.md` in it and a row in the index table above. The file
  format is in `conventions/_context.md`, section "Spine file format".
- A `_context.md` states what an agent can learn there and when to read it. It is
  direction, not documentation. One line per entry, no status.
- Add a keyword routing row when a new system or topic gets a guide.
- Prefer updating an existing guide over creating a near-duplicate.
