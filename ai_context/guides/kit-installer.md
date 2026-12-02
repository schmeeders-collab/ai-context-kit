# install.py

**Location:** `install.py`; tests in `tests/test_install.py`; placeholder contract in
[`../contracts/placeholders.md`](../contracts/placeholders.md).

Copies `template/` into a project folder and fills in the placeholders.

```
python3 install.py TARGET --project NAME --owner NAME [--date YYYY-MM-DD] [--force] [--dry-run]
python3 install.py TARGET --todo
```

## What it does

1. Every file under `template/` is written to the same relative path under `TARGET`, with
   `{{KEY}}` placeholders replaced and `__MONTH__` in a file name replaced by the month.
2. **A file that already exists is kept** and reported as `kept`, unless `--force`. This is
   what makes it safe to run in a project that already has a `CLAUDE.md` or a `docs/`.
3. A block is appended to `TARGET/.gitignore` (created if missing) once; the marker line
   `# ai_context spine` prevents a second copy.
4. It lists the `TODO(setup)` markers left in the project. `--todo` does only this step.
   A marker written in backticks is a mention and is not listed.

`--dry-run` prints what would be written and writes nothing.

## Decisions built in

- No merge. When a file exists the installer does not try to combine it with the template;
  a person or an agent compares the two. Merging instruction files automatically would hide
  conflicts between rules.
- No state is kept in the project: there is no version file and no record of the install
  beyond the changelog entry the template carries.
- The `--todo` scan reads `.md`, `.json`, `.py` and `.toml` files and skips `.git`, `.venv`,
  `node_modules`, `__pycache__` and any folder named `template`.

## Limits

- No upgrade path: bringing a newer template into a project that already has the spine is a
  manual comparison. Only `tests/docs/test_lazy_spine.py` is meant to be copied over as is.
- `--force` overwrites filled-in files with the blank template. There is no backup.

## Extending

- A new placeholder: add it to `values` in `main`, to the contract, and to the test that
  checks no `{{` is left after an install.
