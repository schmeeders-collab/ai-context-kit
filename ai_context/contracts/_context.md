---
name: contracts
description: Rules for the kit's formats and one contract file per format.
type: index
---

# contracts: formats other code depends on

**Teaches:** the exact shape of the formats ai-context-kit defines for itself and for the
projects it is installed into.

**Read when:** before changing the installer, a template file's placeholders, or the
frontmatter the spine test reads.

**Write when:** a format is added or changed (in the same slice as the code), or a format is
found to have no contract.

## Rules

- One file per format, named after it. Each states: owner (the code that defines it), where
  instances live, every field with type and optionality, invariants, and how it may change.
- The contract follows the code. If they disagree, verify which is right, fix the other, and
  record it in the changelog.
- The `_context.md` format itself is specified in
  [`../conventions/_context.md`](../conventions/_context.md), section "Spine file format".

## Contracts

- [`placeholders.md`](placeholders.md): the `{{KEY}}` placeholders, the `__MONTH__` file-name token and the `TODO(setup)` marker.
