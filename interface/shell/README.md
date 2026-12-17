# Shell

**Module:** `interface/shell/`

## Purpose

Top-level browser shell hosting chrome pages, windows and global UI regions.

## Responsibilities

Own the capability described above. Expose explicit interfaces, keep internals private, document defaults and failure behaviour, and add tests appropriate to the module's risk when it is implemented.

## Dependencies

Domain facades, `engine` contracts, `interface/design-system`

## Planned internal layout

When implementation starts, follow the frontend layout in `docs/development/build-system.md`: `components/`, `pages/`, `styles/`, `state/`, `hooks/`, `services/`, `types/`, `tests/` and `index.ts`. Create only directories that receive real content. Privileged chrome and web-content contexts are separate bundles. No bundle toolchain is chosen yet, so no placeholder build files exist.

## Status

Scaffold only in the layout phase. The README and directory exist; no implementation exists unless the root README reports an implemented tool. See `docs/development/roadmap.md` for the delivery phase.
