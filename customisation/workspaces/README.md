# Workspaces

**Module:** `customisation/workspaces/`

## Purpose

Named groups of windows, tabs, layout and workspace settings with export rules.

## Responsibilities

Own the capability described above. Expose explicit interfaces, keep internals private, document defaults and failure behaviour, and add tests appropriate to the module's risk when it is implemented.

## Dependencies

`ownership` storage port, `core/configuration`, `interface/tab-groups` model

## Planned internal layout

When implementation starts, follow the C++ module layout in `docs/development/build-system.md`: `include/browser/workspaces/`, `src/`, `tests/unit/`, `tests/integration/` and a `CMakeLists.txt` only when the module is a Gecko-independent host target. Gecko-facing portions live in `engine/gecko/` and are built by `mach`. Rust is used only where Gecko requires it. Create only directories that receive real content.

## Status

Scaffold only in the layout phase. The README and directory exist; no implementation exists unless the root README reports an implemented tool. See `docs/development/roadmap.md` for the delivery phase.
