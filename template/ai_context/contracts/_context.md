---
name: contracts
description: Rules for stored and exchanged formats and one contract file per format.
type: index
---

# contracts: formats other code depends on

**Teaches:** the exact shape of every stored or exchanged format in {{PROJECT}} (database
tables, file formats, API and message payloads): fields, types, which are required, which
are sensitive, and who owns the format.

**Read when:** before writing code that reads or writes one of these formats. Never assume a
field name or type.

**Write when:** a format is added or changed (in the same slice as the code), or a format is
found to have no contract.

## Rules

- One file per format, named after it. Each states: owner (the code that defines it), where
  instances live, every field with type and optionality, sensitive fields, invariants, and
  how the format may change (versioning or migration).
- The contract follows the code. If they disagree, verify which is right, fix the other, and
  record it in the changelog.

## Contracts

No contracts yet. Add one line per contract here.
