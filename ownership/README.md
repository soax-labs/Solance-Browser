# Ownership (`ownership/`)

Keeps user data local, inspectable, portable, backupable and permanently deletable without an account.

## Responsibilities

Profile discovery and locking, data inventory, class-based export and import, backup and restore, portability, local-first rules, optional encryption, sync exposure of local data, storage management and deletion.

## Modules

| Module | Purpose |
| --- | --- |
| [`data-management/`](data-management/README.md) | Data-class inventory, metadata and safe access boundaries for user-owned data. |
| [`profile-management/`](profile-management/README.md) | Profile discovery, creation, naming, locking, switching, repair and boundary enforcement. |
| [`data-export/`](data-export/README.md) | Class-based export manifest, staging, integrity checks and atomic output. |
| [`data-import/`](data-import/README.md) | Staged import, format detection, validation, preview, rollback and cross-browser adapters. |
| [`portability/`](portability/README.md) | Documented formats, version compatibility and cross-platform profile portability rules. |
| [`backup/`](backup/README.md) | User-controlled backup creation, optional protection and destination handling. |
| [`restore/`](restore/README.md) | Backup validation, staged restore, conflict handling and partial-class reporting. |
| [`local-first/`](local-first/README.md) | Local-first guarantees, offline operation rules and accountless data access constraints. |
| [`encryption/`](encryption/README.md) | User-facing encryption policy for profiles, exports and backups using secure-storage primitives. Recovery design is open. |
| [`sync/`](sync/README.md) | Defines which local data classes may be exposed to optional sync and tracks local sync state. No transport or provider code. |
| [`storage-management/`](storage-management/README.md) | Profile, cache and runtime storage accounting, quota checks and safe file operations. |
| [`deletion/`](deletion/README.md) | Class-aware deletion primitives, lock release, partial-failure reporting and honest secure-erase wording. |

## Boundaries and dependencies

Depends on `core` and the `security` secure-storage facade. Storage adapters for Gecko data are implemented through ports in `engine/gecko/`. Sync transport lives in top-level `sync/`; this subsystem owns only which local data may be selected.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
