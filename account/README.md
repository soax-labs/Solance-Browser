# Account and Identity (`account/`)

Provides local identity and optional authentication without making an account mandatory.

## Responsibilities

Local identity records, optional authentication flows, accountless-mode guarantees and recovery design.

## Modules

| Module | Purpose |
| --- | --- |
| [`local-identity/`](local-identity/README.md) | Local profile identity and device labels that require no remote account. |
| [`authentication/`](authentication/README.md) | Optional authentication flows for user-selected services, with no mandatory Solance account. |
| [`accountless-mode/`](accountless-mode/README.md) | Guarantees and tests that all normal features work with no account or sign-in. |
| [`recovery/`](recovery/README.md) | Design for recovery of optional identity or sync access without weakening local ownership. Not yet specified. |

## Boundaries and dependencies

Depends on `core` and the `security` secure-storage facade. Normal browser operation must work with no account, no sign-in and no Solance server. Sync uses this facade only when the user enables it.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
