# Claude Code settings reference

What the JSON settings in this method are, what each rule in the template does, and what
they cannot do. This describes Claude Code. Codex does not read these files.

**Not verified against the current Claude Code documentation.** The behaviour described
here was written from the agent's knowledge on 2026-12-02. Check `/permissions` inside
Claude Code, or its settings documentation, before relying on a detail.

## The files

| File | Committed | Whose | Use it for |
|---|---|---|---|
| `~/.claude/settings.json` | No (your home folder) | You, every project | Model, theme, status line, personal defaults |
| `<project>/.claude/settings.json` | **Yes** | Everyone on the project | Permission rules that express the project's rules |
| `<project>/.claude/settings.local.json` | No (ignored) | You, this project | Your own extra allowances on this machine |

When the same setting appears in more than one file, the more specific file wins: local
over project over user. Permission lists from all files are combined, and across all of
them **deny beats ask, and ask beats allow**. A personal `allow` therefore cannot switch
off a committed `deny`.

The template installs only the committed project file and adds the local file to
`.gitignore`.

## The template's file

```json
{
  "permissions": {
    "allow": ["Bash(git status)", "Bash(git diff *)", "Bash(git log *)", "..."],
    "ask":   ["Bash(git push *)", "Bash(git pull *)", "Bash(git reset *)", "..."],
    "deny":  ["Bash(git add -A)", "Read(./.env)", "Read(./secrets/**)", "..."]
  }
}
```

| List | Rules | Why |
|---|---|---|
| `allow` | `git status`, `git diff`, `git log` | Read-only, and the rules tell agents to run them constantly. |
| `ask` | `git push`, `fetch`, `pull`, `remote`, `rebase`, `reset`, `stash`, `switch`, `checkout`, `commit --amend`, `gh pr create` | The Git rule allows each of these only when the owner asks for that exact action. `ask` makes Claude Code stop for a confirmation, so a forgotten rule becomes a prompt, not a push. They are not in `deny`, because the owner does sometimes ask for them. |
| `deny` | `git add -A`, `git add --all`, `git add .` | The rule is "explicit paths only", with no exception. |
| `deny` | `Read(./.env)`, `Read(./.env.*)`, `Read(./secrets/**)`, `Read(./**/*.pem)`, `Read(./**/*.key)` | Secret values should not enter a conversation. |

## Rule syntax

- `Tool` alone matches every use of the tool. `Tool(pattern)` narrows it.
- **Bash:** the pattern is matched against the command. `Bash(git push)` matches exactly
  that; `Bash(git push *)` matches it followed by arguments. The template lists both forms
  so that neither is missed. A space before `*` keeps `Bash(ls *)` from matching `lsof`.
- **Read and Edit:** the pattern is a path in `.gitignore` style. `./` is relative to the
  project, `~/` to your home folder, `**` crosses folders.

## What these rules cannot do

- **They are not a sandbox.** A command wrapped inside another (a shell script, `bash -c`,
  `xargs`) may not match a rule written for the plain command.
- **A `Read` deny rule covers Claude Code's own file tools.** It does not stop a shell
  command such as `cat` from printing the same file.
- **Only Claude Code reads them.** Codex and other agents are bound by `AGENTS.md` alone.
- **They do not express conditions.** "Push only when the owner literally says please push"
  cannot be written as a permission rule. That is why the rule stays in `AGENTS.md` and the
  setting is only a prompt.

## Adapting the file to a project

- Add the project's test command to `allow`, for example
  `"Bash(.venv/bin/python -m pytest *)"`.
- Put commands that act on the outside world in `ask`. pentest-suite does this for
  `pts run` and for scanners started directly.
- Put edits that must never happen in `deny`, for example `"Edit(./scope/**)"`.
- Keep the file in step with `AGENTS.md`: when a rule there changes, change the matching
  setting in the same commit and note it under "Claude Code specifics" in `CLAUDE.md`.
- The spine test checks that the file parses, that every rule has the form `Tool` or
  `Tool(pattern)`, and that no list holds a duplicate.

## A personal local file

`.claude/settings.local.json`, not committed, for what only you want:

```json
{
  "permissions": {
    "allow": ["Bash(.venv/bin/python -m pip install *)"]
  }
}
```

## Amber's different choice

Amber ignores the whole `/.claude/` folder and has no committed command rules (its decision
D26, in `ai_context/pilot/DECISIONS.md` there). Its `AGENTS.md` says: "These rules are the
boundary. There are no committed command guardrails for them". A project that prefers that
deletes `.claude/settings.json`, ignores `/.claude/`, and replaces the last bullet of the
Git section in `AGENTS.md` and the settings bullet in `CLAUDE.md` accordingly.
