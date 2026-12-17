# Toolchains

**Module:** `build/toolchains/`

## Purpose

Pinned compiler, SDK and overlay toolchain requirements for each supported platform. Not defined yet.

## Responsibilities

Own the capability described above. Expose explicit interfaces, keep internals private, document defaults and failure behaviour, and add tests appropriate to the module's risk when it is implemented.

## Dependencies

Mozilla mach bootstrap, platform SDKs

## Status

Scaffold only in the layout phase. The README and directory exist; no implementation exists unless the root README reports an implemented tool. See `docs/development/roadmap.md` for the delivery phase.
