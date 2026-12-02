# Build sequence

Every accepted build item has a label here before work starts. Labels are permanent: never
reuse or renumber one. The same label appears in [the tracker](../../docs/work-tracker.md).

Label form: `S<slice>-<nn>-<SHORT-NAME>` (for example `S2-01-PARSER`). A deferred gate that
blocks work until something outside the build happens is `PB-<AREA>-<nn>`.

Status words: PLANNED, IN PROGRESS, BUILT (code and automated tests exist; an agent check),
ACCEPTED (the owner checked it; give the date), DEFERRED, RETIRED.

| Label | Status | Deliverable |
|---|---|---|
| S0-01-SPINE | BUILT {{DATE}} | The ai_context spine, agent instruction files, settings and the spine test |

TODO(setup): add the project's slices.
