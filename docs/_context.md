---
name: docs
description: Index of the human-readable documents on adopting and understanding the ai_context method.
type: index
---

# docs: human documentation index

**Teaches:** which human-readable documents exist, what each explains, and where to start.

**Read when:** locating instructions for a person, creating or revising a document, or
checking whether a topic is already documented.

**Write when:** a document is added, renamed, removed or materially changes scope. Keep this
index synchronized in the same change.

[`README.md`](README.md) is the human landing page. This file is the compact agent-facing
index. Implementation detail and decision history belong in
[`ai_context/`](../ai_context/_context.md).

## Current state

- [Handoff](HANDOFF.md): single restart entry point for the next agent; stable name, replaced at each handoff.
- [Work tracker](work-tracker.md): current status, open questions and the ordered task list.

## Using the method

- [Setup guide](setup-guide.md): step by step from `install.py` to a filled-in, tested, committed spine, with a checklist.
- [Methodology](methodology.md): the three layers, where each kind of record goes, the reason for every rule, how Amber differs.
- [Settings reference](settings-reference.md): the Claude Code JSON settings: files, each template rule, syntax, limits, adapting.
