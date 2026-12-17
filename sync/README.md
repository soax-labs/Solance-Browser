# Optional Sync (`sync/`)

Synchronises selected data classes between devices when the user chooses to enable it.

## Responsibilities

Provider contracts, sync encryption, conflict resolution, synchronisation protocol, selective sync and sync settings.

## Modules

| Module | Purpose |
| --- | --- |
| [`providers/`](providers/README.md) | Provider contract and adapter boundary for self-hosted, file-based or third-party sync transports. |
| [`encryption/`](encryption/README.md) | Encryption and key model for sync records, including metadata minimisation. End-to-end design is unresolved. |
| [`conflict-resolution/`](conflict-resolution/README.md) | Deterministic conflict handling for offline edits and concurrent devices. |
| [`synchronisation/`](synchronisation/README.md) | Provider-neutral sync protocol, change tracking and transfer orchestration. Disabled until configured. |
| [`selective-sync/`](selective-sync/README.md) | Per-data-class sync selection and enforcement so unselected data never leaves the device. |
| [`sync-settings/`](sync-settings/README.md) | User-facing sync configuration model, provider status and disable/remove semantics. |

## Boundaries and dependencies

Depends on `core`, `ownership`, `account` and `security` facades. Sync is off by default, providers are replaceable and local data stays complete when sync is disabled or removed. Encryption and protocol decisions are open.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
