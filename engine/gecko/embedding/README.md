# Embedding

**Module:** `engine/gecko/embedding/`

## Purpose

Minimal in-tree Gecko application startup and embedding glue for the pinned source overlay. This is not a standalone embedding API.

## Responsibilities

Own the capability described above. Expose explicit interfaces, keep internals private, document defaults and failure behaviour, and add tests appropriate to the module's risk when it is implemented.

## Dependencies

Pinned Gecko source, `engine/gecko/runtime`

## Planned internal layout

When implementation starts, place Gecko-facing code and overlay headers under this module, with shared contracts in `engine/gecko/interfaces/`. This code is compiled inside the pinned Gecko source overlay by `mach`, not by CMake. Tests that need Gecko live under `tests/integration/` with the `gecko` label or in the overlay test harness. Do not add placeholder Gecko sources or a fake `libxul` target.

## Status

Scaffold only in the layout phase. The README and directory exist; no implementation exists unless the root README reports an implemented tool. See `docs/development/roadmap.md` for the delivery phase.
