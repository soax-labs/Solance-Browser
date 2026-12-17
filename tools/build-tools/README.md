# Build Tools

**Module:** `tools/build-tools/`

## Purpose

Developer helpers for host builds and overlay workflows, without duplicating CMake or mach logic.

## Responsibilities

Own the capability described above. Expose explicit interfaces, keep internals private, document defaults and failure behaviour, and add tests appropriate to the module's risk when it is implemented.

## Dependencies

`build/cmake`, future overlay entry points

## Status

Scaffold only in the layout phase. The README and directory exist; no implementation exists unless the root README reports an implemented tool. See `docs/development/roadmap.md` for the delivery phase.
