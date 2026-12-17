# Lifecycle

**Module:** `app/lifecycle/`

## Purpose

Lifecycle manager, crash recovery and session restore orchestration across startup and shutdown.

## Responsibilities

Own the capability described above. Expose explicit interfaces, keep internals private, document defaults and failure behaviour, and add tests appropriate to the module's risk when it is implemented.

## Dependencies

`app/bootstrap`, `ownership`, `engine/sessions`, `engine/gecko/lifecycle`

## Planned internal layout

When implementation starts, follow the C++ module layout in `docs/development/build-system.md`: `include/browser/lifecycle/`, `src/`, `tests/unit/`, `tests/integration/` and a `CMakeLists.txt` only when the module is a Gecko-independent host target. Gecko-facing portions live in `engine/gecko/` and are built by `mach`. Rust is used only where Gecko requires it. Create only directories that receive real content.

## Status

Scaffold only in the layout phase. The README and directory exist; no implementation exists unless the root README reports an implemented tool. See `docs/development/roadmap.md` for the delivery phase.
