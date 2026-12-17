# Gecko

**Module:** `engine/gecko/`

## Purpose

Pinned Gecko boundary. Only code in this subtree may use Mozilla interfaces, XPCOM, WebIDL, privileged Gecko modules or preferences.

## Responsibilities

Own the capability described above. Expose explicit interfaces, keep internals private, document defaults and failure behaviour, and add tests appropriate to the module's risk when it is implemented.

## Dependencies

`engine` contracts, `core` and domain policy ports. Gecko source is external.

## Child modules

| Module | Purpose |
| --- | --- |
| [`integration/`](integration/README.md) | Gecko-facing adapters, hook points and reviewed upstream changes that apply privacy, security, ownership and extension policy. |
| [`embedding/`](embedding/README.md) | Minimal in-tree Gecko application startup and embedding glue for the pinned source overlay. This is not a standalone embedding API. |
| [`runtime/`](runtime/README.md) | Gecko runtime handle, main-loop integration, process type and shutdown hooks. |
| [`lifecycle/`](lifecycle/README.md) | Product startup, shutdown, restart and update hand-off inside the Gecko application. |
| [`preferences/`](preferences/README.md) | Default Gecko preference values and mapping from validated Solance configuration to supported Gecko preferences or component settings. |
| [`profiles/`](profiles/README.md) | Integration with the Gecko toolkit profile service, profile directories, locks and startup paths. |
| [`permissions/`](permissions/README.md) | Integration with Gecko permission storage, principals and prompt routing for the permission facade. |
| [`interfaces/`](interfaces/README.md) | Internal contracts and representative mapping between Gecko-facing adapters and the rest of the engine layer. Names must be verified at the pinned revision. |

## Planned internal layout

When implementation starts, place Gecko-facing code and overlay headers under this module, with shared contracts in `engine/gecko/interfaces/`. This code is compiled inside the pinned Gecko source overlay by `mach`, not by CMake. Tests that need Gecko live under `tests/integration/` with the `gecko` label or in the overlay test harness. Do not add placeholder Gecko sources or a fake `libxul` target.

## Status

Scaffold only in the layout phase. The README and directory exist; no implementation exists unless the root README reports an implemented tool. See `docs/development/roadmap.md` for the delivery phase.
