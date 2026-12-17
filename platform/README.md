# Platform Layer (`platform/`)

Isolates operating-system differences behind narrow, testable adapters.

## Responsibilities

Common platform contracts and implementations for Windows, Linux, macOS and Android (if in scope).

## Modules

| Module | Purpose |
| --- | --- |
| [`common/`](common/README.md) | Platform contracts for paths, permissions, secure storage handles, accessibility, notifications and process helpers. No domain knowledge. |
| [`windows/`](windows/README.md) | Windows implementation of platform contracts and packaging-specific runtime integration. |
| [`linux/`](linux/README.md) | Linux implementation of platform contracts, including desktop portal and keyring adapters where appropriate. |
| [`macos/`](macos/README.md) | macOS implementation of platform contracts, including keychain and application bundle conventions. |
| [`android/`](android/README.md) | Android platform adapters if Android is included in scope. GeckoView would be the only viable engine path; scope is undecided. |

## Boundaries and dependencies

Platform modules depend only on `platform/common` contracts. `core` uses those contracts. Platform code must not contain browser privacy policy or call Gecko. Android support is an open decision.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
