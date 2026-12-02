---
name: security
description: Register of known and fixed security issues in ai-context-kit code, credentials and deployment.
type: register
---

# security: issue register

**Teaches:** which security issues are known, which are fixed, and what was done about each.

**Read when:** before changing authentication, authorization, secrets handling, parsing of
untrusted input, or anything that widens what is exposed.

**Write when:** an issue is found or fixed. Never record a secret value here, only where it
lives and what was changed.

## Files

- [`REGISTER.md`](REGISTER.md): one row per security issue with its status and source.
