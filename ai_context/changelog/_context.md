---
name: changelog
description: Monthly logs of meaningful changes to ai-context-kit and why they were made.
type: log
---

# changelog: record of changes

**Teaches:** what has changed in ai-context-kit, when, and why. Git history records what
changed; this records why, and what it means for agents.

**Read when:** you need to know how the project got to its current state, or whether
something you are about to do has been tried or decided before.

**Write when:** you make any meaningful change: a new system, an interface change, a design
decision, a dependency, infrastructure. Typos and formatting need no entry.

## Format

One file per month: `YYYY-MM.md`, newest entries at the top. Each entry:

```markdown
## YYYY-MM-DD — short title (slice label)
- What changed (systems touched, not a file list)
- Why, with the decision number (D-number) or the owner's words when they decided it
- Agent choices the owner can veto, if any
- What is not done or not verified
- Follow-ups, if any
```

Keep entries short:

- About five bullets. An entry is the reason for a change, not its evidence log.
- Test tallies, command output, file lists and step-by-step narratives go in the system
  guide or the commit message, not here.
- One entry per completed slice.

## Log files

- [`2026-12.md`](2026-12.md)
