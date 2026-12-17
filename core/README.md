# Core Runtime (`core/`)

Provides Gecko-independent runtime services used by every other subsystem.

## Responsibilities

Runtime hosting, process identity, lifecycle phases, dependency injection, typed events, IPC envelopes, configuration validation, module registry, capabilities, feature flags, errors, logging and local diagnostics.

## Modules

| Module | Purpose |
| --- | --- |
| [`runtime/`](runtime/README.md) | Process-wide runtime host, environment description and service table. |
| [`process/`](process/README.md) | Process identity, single-instance coordination and process-boundary helpers. Gecko owns sandbox and process isolation. |
| [`lifecycle/`](lifecycle/README.md) | Lifecycle phase contracts and ordered startup/shutdown hooks used by `app/lifecycle`. |
| [`dependency-injection/`](dependency-injection/README.md) | Service registration and resolution contracts with explicit lifetimes. No hidden global mutable state. |
| [`event-system/`](event-system/README.md) | Typed local publish/subscribe events with payload ownership and error isolation. |
| [`messaging/`](messaging/README.md) | Typed local IPC message envelopes and validation between allowed process or context boundaries. |
| [`configuration/`](configuration/README.md) | Layered configuration loading, merge, validation, policy locks, migration and change events. Public contract is in `docs/api/configuration-api.md`. |
| [`module-registry/`](module-registry/README.md) | Declarative registry of modules, capabilities and enablement state. No remote or dynamic code loading. |
| [`capability-system/`](capability-system/README.md) | Capability descriptors and checks used to authorise internal interfaces and sensitive operations. |
| [`feature-flags/`](feature-flags/README.md) | Local compile-time and runtime flags for staged delivery. Never a remote experiment or tracking channel. |
| [`error-handling/`](error-handling/README.md) | Error and result types, failure classes and diagnostic context that avoid silent failure. |
| [`logging/`](logging/README.md) | Structured local logging with redaction, rotation and retention rules. No upload path. |
| [`diagnostics/`](diagnostics/README.md) | Local diagnostic snapshots and health checks that a user may inspect or explicitly export. |

## Boundaries and dependencies

Depends only on `platform/common` and the C++ standard library. It must not depend on domain modules, engine adapters or the interface. Nothing in `core/` may call Gecko.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
