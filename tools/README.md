# Development Tools (`tools/`)

Provides development-time utilities for generation, formatting, validation, migration, profile inspection, privacy auditing and builds.

## Responsibilities

Schema and layout validators, future generators, formatters, migration helpers, profile and privacy audit tools, build helpers and developer utilities.

## Modules

| Module | Purpose |
| --- | --- |
| [`code-generation/`](code-generation/README.md) | Future generators for schemas, API docs and repetitive module metadata. Must be deterministic and offline. |
| [`formatters/`](formatters/README.md) | Formatter configuration and wrappers for C++, TypeScript, Python and documentation when those languages land. |
| [`validators/`](validators/README.md) | Scaffold validator and its development-only dependency. Future validators cover dependencies, schemas, licenses and no-egress checks. |
| [`migration-tools/`](migration-tools/README.md) | Inspection and dry-run helpers for configuration, profile and data-format migrations. |
| [`profile-tools/`](profile-tools/README.md) | Local profile inspection, export verification and fixture generation tools. They never upload data. |
| [`privacy-auditing/`](privacy-auditing/README.md) | Local tools to audit network endpoints, defaults and privacy policy consistency. No telemetry endpoint. |
| [`build-tools/`](build-tools/README.md) | Developer helpers for host builds and overlay workflows, without duplicating CMake or mach logic. |
| [`developer-utilities/`](developer-utilities/README.md) | Small shared developer helpers that do not fit another tools category, added only when needed. |

## Boundaries and dependencies

Tools are not shipped in the browser and must not require network access by default. They may read user data only with explicit paths and must never upload it. The only executable tool now is the scaffold validator.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
