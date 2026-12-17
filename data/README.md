# Data (`data/`)

Holds versioned schemas, defaults, policies, templates and migration definitions that shape browser behaviour and user data.

## Responsibilities

JSON schemas for configuration, privacy presets and themes; safe defaults; migration metadata; policy templates; starter templates; seed policy documentation.

## Modules

| Module | Purpose |
| --- | --- |
| [`schemas/`](schemas/README.md) | JSON Schema files for configuration, privacy presets and theme manifests, plus future user-data formats. |
| [`migrations/`](migrations/README.md) | Ordered, tested configuration and data-format migrations. No migration is implemented yet. |
| [`defaults/`](defaults/README.md) | Shipped safe defaults for configuration and privacy presets. Changing a default requires review. |
| [`policies/`](policies/README.md) | Policy templates and policy-lock data, with provenance. No remote policy fetch by default. |
| [`templates/`](templates/README.md) | Starter files users can copy and edit, currently a theme package template. |
| [`seed/`](seed/README.md) | Placeholder for intentional initial data shipped with a new profile. Empty by default; no seed data is defined. |

## Boundaries and dependencies

Data files are loaded through typed validators. They contain no executable code, no secrets and no silent remote references. Changing a default or schema needs a version decision and tests.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
