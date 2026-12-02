# Contract: template placeholders

- **Owner:** `install.py` (`main` builds the values, `render` replaces them).
- **Live in:** every text file under `template/`.

## Content placeholders

Written as two opening braces, the key, two closing braces.

| Key | Value | Example |
|---|---|---|
| `PROJECT` | `--project` as given | `pentest-suite` |
| `OWNER` | `--owner` as given: the name the rules use for the person agents answer to | `Robert` |
| `DATE` | `--date`, default today, `YYYY-MM-DD` | `2026-12-02` |
| `MONTH` | Year and month of `DATE` | `2026-12` |
| `MONTH_NAME` | Month name and year of `DATE` | `December 2026` |

## File-name token

`__MONTH__` in a template path is replaced by the `MONTH` value. Used for the first
changelog file.

## Setup marker

`TODO(setup)` marks text a project must replace. The installer lists the markers that
remain; `install.py TARGET --todo` lists them again later. The marker is not a placeholder
and is never replaced automatically.

## Invariants

- After an install no `{{` may remain in the installed files (`tests/test_install.py`).
- An unknown key is left as written, which that test then catches.
- Values are inserted as plain text. A value containing Markdown table or link characters
  is not escaped.
