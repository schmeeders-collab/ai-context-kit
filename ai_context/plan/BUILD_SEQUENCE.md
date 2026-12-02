# Build sequence

Every accepted build item has a label here before work starts. Labels are permanent: never
reuse or renumber one. The same label appears in [the tracker](../../docs/work-tracker.md).

Label form: `S<slice>-<nn>-<SHORT-NAME>`. A deferred gate that blocks work until something
outside the build happens is `PB-<AREA>-<nn>`.

Status words: PLANNED, IN PROGRESS, BUILT (code and automated tests exist; an agent check),
ACCEPTED (Robert checked it; with the date), DEFERRED, RETIRED.

| Label | Status | Deliverable |
|---|---|---|
| S0-01-SPINE | BUILT 2026-12-02 | This repository's own spine |
| S1-01-TEMPLATE | BUILT 2026-12-02 | The template. [Guide](../guides/kit-template.md) |
| S1-02-INSTALLER | BUILT 2026-12-02 | `install.py`. [Guide](../guides/kit-installer.md) |
| S1-03-SPINE-TEST | BUILT 2026-12-02 | The generic spine test. [Guide](../guides/kit-spine-test.md) |
| S1-04-DOCS | BUILT 2026-12-02 | Setup guide, methodology and settings reference under `docs/` |

No further slice has been accepted.
