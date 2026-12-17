# Signing

**Module:** `build/signing/`

## Purpose

Signing workflow definitions and verification hooks. Keys are external secrets and never committed.

## Responsibilities

Own the capability described above. Expose explicit interfaces, keep internals private, document defaults and failure behaviour, and add tests appropriate to the module's risk when it is implemented.

## Dependencies

`security/update-verification`, `packaging/update-manifests`

## Status

Scaffold only in the layout phase. The README and directory exist; no implementation exists unless the root README reports an implemented tool. See `docs/development/roadmap.md` for the delivery phase.
