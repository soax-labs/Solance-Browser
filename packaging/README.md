# Packaging and Releases (`packaging/`)

Defines platform packages, distribution metadata, update manifests and release notes.

## Responsibilities

Windows, Linux and macOS package definitions, distribution channels, update manifests and release-note templates.

## Modules

| Module | Purpose |
| --- | --- |
| [`windows/`](windows/README.md) | Windows package definitions and installer metadata. Installer technology and signing are unresolved. |
| [`linux/`](linux/README.md) | Linux package definitions, repository metadata and desktop-entry rules. Exact formats are unresolved. |
| [`macos/`](macos/README.md) | macOS application bundle, notarisation and package definitions. Apple developer identity is unresolved. |
| [`distribution/`](distribution/README.md) | Release channels, distribution policy, update-source declaration and artifact naming. |
| [`update-manifests/`](update-manifests/README.md) | Signed update metadata format, channel manifests and verification rules. Format is not designed yet. |
| [`release-notes/`](release-notes/README.md) | Release-note templates and per-release notes covering privacy, security and data-format changes. |

## Boundaries and dependencies

Packaging consumes signed build artifacts from `build/` and never contains signing keys. Update manifests and release notes are versioned. No package pipeline is implemented in the layout phase.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
