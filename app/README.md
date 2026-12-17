# Application Shell (`app/`)

Owns process entry, startup composition and application lifecycle. It wires subsystems together and holds no browser policy of its own.

## Responsibilities

Entry argument handling, startup ordering, bootstrap checks, dependency registration and lifecycle orchestration. It selects concrete adapters and passes them through explicit interfaces.

## Modules

| Module | Purpose |
| --- | --- |
| [`main/`](main/README.md) | Process entry point, application object and application context. Planned files are main.cpp, application.cpp, application.hpp, startup.cpp, shutdown.cpp and application_context.hpp. |
| [`bootstrap/`](bootstrap/README.md) | Startup checks, initialization order and dependency registry. It fails visibly and never contacts the network. |
| [`lifecycle/`](lifecycle/README.md) | Lifecycle manager, crash recovery and session restore orchestration across startup and shutdown. |

## Boundaries and dependencies

This is the composition root: it may reference every subsystem for wiring. Business rules stay in domain modules. Gecko startup details remain inside `engine/gecko/`.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
