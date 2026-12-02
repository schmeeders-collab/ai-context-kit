# The spine test

**Location:** `template/tests/docs/test_lazy_spine.py` (the original) and
`tests/docs/test_lazy_spine.py` (this repository's identical copy).

A pytest file that reads only Markdown and one JSON file. It imports nothing from the
project, so it runs unchanged in a project written in any language.

## What each test enforces

| Test | Rule |
|---|---|
| `test_spine_roots_exist` | `ai_context/` and `docs/` exist |
| `test_every_spine_folder_has_context` | Every folder below them has a `_context.md` |
| `test_context_files_have_frontmatter_and_headers` | `name`, `description`, `type` (one of five), no `status`; Teaches / Read when / Write when |
| `test_every_file_and_folder_is_indexed` | Each `_context.md` links every sibling `.md` file and subfolder |
| `test_index_entries_are_one_short_line` | A bullet or table row holding a link is one line of at most 200 characters |
| `test_relative_links_resolve` | Every relative link in `AGENTS.md`, `CLAUDE.md`, `README.md` and spine Markdown points at a real path |
| `test_guides_name_their_code_location` | Every guide has a `**Location:**` line |
| `test_handoff_has_a_stable_name` | `docs/HANDOFF.md` exists; no dated handoff file or link |
| `test_human_landing_page_links_to_spine` | `docs/README.md` links `_context.md` |
| `test_agents_and_claude_files_stay_in_sync` | Import line, identical sync blocks, both tool sections, required hard rules present in `AGENTS.md`, no hard-rule heading repeated in `CLAUDE.md` |
| `test_claude_settings_are_valid` | A committed `.claude/settings.json` parses and its permission lists are well formed and free of duplicates |

## Details worth knowing

- A folder is skipped when its parent `_context.md` names it in `generated: [a, b]`. Use it
  for asset folders and local-only folders.
- A "hard rule" is a second-level heading in `AGENTS.md` ending in `ABSOLUTE RULE` or
  `ABSOLUTE RULES`. Two are required: Uncertainty, and Git and version control. A project
  may add more; the test then keeps them out of `CLAUDE.md`.
- Links inside fenced code blocks are checked too. Write example links in a way that
  resolves, or without the `](` form.

## Changing it

Change the template's copy, copy it over this repository's, and run the tests:
`tests/test_install.py` fails while the two differ. Differences from Amber's original test:
the hard-rule check is generic instead of naming Amber's three, zero guides are allowed, and
the roots check, the `docs/README.md` check and the settings check were added.
