# External Integrations (`integrations/`)

Documents contracts and metadata for Mozilla, search providers, password managers, sync providers, operating systems and external services.

## Responsibilities

Provider interfaces, compatibility notes, disclosure metadata and required configuration fields. Runtime adapters live in the owning module, not here.

## Modules

| Module | Purpose |
| --- | --- |
| [`mozilla/`](mozilla/README.md) | Notes and contracts for the pinned Gecko source, compatibility surfaces, upstream contacts and patch tracking. |
| [`search-providers/`](search-providers/README.md) | Search provider descriptor format, privacy fields and opt-in rules. No provider is bundled as a remote default. |
| [`password-managers/`](password-managers/README.md) | Optional external password-manager contracts and disclosure. Local manager is the default. |
| [`sync-providers/`](sync-providers/README.md) | Provider capability descriptions, disclosure and conformance requirements for optional sync. |
| [`operating-systems/`](operating-systems/README.md) | OS integration notes for file handlers, defaults, desktop portals, keychains and notifications. |
| [`external-services/`](external-services/README.md) | Registry format and reviews for any optional remote service, including data sent and default state. |

## Boundaries and dependencies

Contains no runtime code. Every external integration must be optional, disabled unless selected and documented in the privacy network inventory. No hidden remote dependency is permitted.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
