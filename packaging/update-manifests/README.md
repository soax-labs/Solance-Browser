# Update Manifests

**Module:** `packaging/update-manifests/`

## Purpose

Signed update metadata format, channel manifests and verification rules. Format is not designed yet.

## Responsibilities

Own the capability described above. Expose explicit interfaces, keep internals private, document defaults and failure behaviour, and add tests appropriate to the module's risk when it is implemented.

## Dependencies

`build/signing`, `security/update-verification`

## Status

Scaffold only in the layout phase. The README and directory exist; no implementation exists unless the root README reports an implemented tool. See `docs/development/roadmap.md` for the delivery phase.
