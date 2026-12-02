# Decisions

Durable decisions, newest first. Each has a permanent number (D1, D2, ...) that is never
reused. Say who decided: {{OWNER}} (quote the words) or an agent (then it is "an agent
decision for {{OWNER}}'s veto", never an approval).

## {{DATE}} — D1: the ai_context spine is the project's agent record

- **What.** Rules live in `AGENTS.md` (imported by `CLAUDE.md`); knowledge lives in
  `ai_context/`; human documents in `docs/`; `tests/docs/test_lazy_spine.py` keeps the
  structure honest.
- **Why.** Every agent session starts with no memory. The spine is what it reads instead.
- **Who.** TODO(setup): {{OWNER}}'s words asking for it, or "agent decision for veto".

## Open decisions

None recorded.
