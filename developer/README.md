# Developer Tools (`developer/`)

Provides local inspection, debugging and extension development tools without creating a hidden remote channel.

## Responsibilities

Devtools integration, console, inspector, network monitor, performance tools, diagnostics, debugging, extension development workflow and configuration inspector.

## Modules

| Module | Purpose |
| --- | --- |
| [`devtools/`](devtools/README.md) | Integration shell for browser developer tools, reusing Gecko devtools where possible. |
| [`console/`](console/README.md) | Browser and page console integration with local-only logging controls. |
| [`inspector/`](inspector/README.md) | DOM, style and accessibility inspection UI backed by Gecko tools. |
| [`network-monitor/`](network-monitor/README.md) | Request inspection with privacy-aware defaults and no automatic capture upload. |
| [`performance/`](performance/README.md) | Performance recording and profiling views backed by Gecko where available. |
| [`diagnostics/`](diagnostics/README.md) | Product diagnostics, event inspection and troubleshooting views. Separate from hidden telemetry. |
| [`debugging/`](debugging/README.md) | Breakpoints, script debugging and extension debugging UI backed by Gecko. |
| [`extension-development/`](extension-development/README.md) | Developer workflow for loading, inspecting and permission-testing local extensions. |
| [`configuration-inspector/`](configuration-inspector/README.md) | Read-only and controlled editor views showing effective configuration, source layers and policy locks. |

## Boundaries and dependencies

Depends on `core`, `privacy`, `security` and `ownership` facades. It reuses Gecko devtools where possible through engine adapters. Diagnostics are local by default and never upload automatically.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
