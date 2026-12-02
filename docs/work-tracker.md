# ai-context-kit work tracker

Last reviewed: 2026-12-02.

The compact current tracker. It mirrors every label in
[BUILD_SEQUENCE.md](../ai_context/plan/BUILD_SEQUENCE.md) with the same identifiers.
"Built" means code and automated tests exist; it is an agent assessment, not Robert's
acceptance.

## Current status

| Slice | What is really there | What is missing |
|---|---|---|
| S0 spine | This repository's own spine, filled in | Robert's review |
| S1 kit | Template, `install.py`, generic spine test, setup guide, methodology, settings reference | Robert's review; use in a project other than pentest-suite; settings behaviour not checked against current documentation |

## Open questions for Robert

1. Create the empty private repository `ai-context-kit` on GitHub, then "please push" (D3).
2. Keep or change the choices in D2?
3. Should Amber's docstring rule and architecture test become an optional template part for
   Python projects?

## Task register

| Label | Status | Task |
|---|---|---|
| S0-01-SPINE | BUILT 2026-12-02 | This repository's own spine |
| S1-01-TEMPLATE | BUILT 2026-12-02 | The template |
| S1-02-INSTALLER | BUILT 2026-12-02 | `install.py` |
| S1-03-SPINE-TEST | BUILT 2026-12-02 | The generic spine test |
| S1-04-DOCS | BUILT 2026-12-02 | Setup guide, methodology, settings reference |
