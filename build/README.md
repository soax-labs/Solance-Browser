# Build Infrastructure (`build/`)

Contains build-time tooling for the two-plane build: CMake host builds and the Mozilla mach overlay build.

## Responsibilities

CMake modules, build scripts, toolchain definitions, packaging helpers, installer definitions, signing hooks and CI automation.

## Modules

| Module | Purpose |
| --- | --- |
| [`cmake/`](cmake/README.md) | CMake options, Gecko overlay path check and test registration helpers for Gecko-independent host builds. |
| [`scripts/`](scripts/README.md) | Build and development scripts for host builds and future overlay workflows. Keep scripts small, offline and documented. |
| [`toolchains/`](toolchains/README.md) | Pinned compiler, SDK and overlay toolchain requirements for each supported platform. Not defined yet. |
| [`packaging/`](packaging/README.md) | Build-time packaging helpers that assemble artifacts for `packaging/`. No signing keys in the repository. |
| [`installers/`](installers/README.md) | Installer build definitions for supported platforms. Installer technology is not chosen yet. |
| [`signing/`](signing/README.md) | Signing workflow definitions and verification hooks. Keys are external secrets and never committed. |
| [`automation/`](automation/README.md) | CI and release automation definitions other than the active GitHub workflow. Planned jobs stay absent until real targets exist. |

## Boundaries and dependencies

Development-time only; nothing here ships as runtime code. Gecko is external and pinned; CMake never links it. Exact overlay build commands are planned for M1.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
