# Extensions (`extensions/`)

Manages extensions and defines the permissioned boundary between extensions and the browser.

## Responsibilities

Solance API definitions, runtime bridge, manager, installation and updates, permissions, sandbox policy, lifecycle, compatibility, developer tools, distribution sources and author documentation.

## Modules

| Module | Purpose |
| --- | --- |
| [`api/`](api/README.md) | Solance extension API definitions, schemas, versioning and permission declarations. Namespace and permission IDs are open. |
| [`runtime/`](runtime/README.md) | Bridge between Solance services and Gecko's WebExtensions host. |
| [`manager/`](manager/README.md) | Installed extension inventory, enable/disable, settings, inspection and removal UI backing. |
| [`installation/`](installation/README.md) | Package validation, signature checks, compatibility preview, install, update and uninstall staging. |
| [`permissions/`](permissions/README.md) | Permission records, install prompts, optional permissions, grants, revocation and enforcement checks. |
| [`sandbox/`](sandbox/README.md) | Sandbox policy contract with Gecko and tests that extension contexts cannot reach privileged APIs. |
| [`lifecycle/`](lifecycle/README.md) | Load, suspend, reload, disable, uninstall and profile-move behaviour for extensions. |
| [`compatibility/`](compatibility/README.md) | Manifest, API, browser-version and permission compatibility checks with limitation reporting. |
| [`developer-tools/`](developer-tools/README.md) | Temporary local loading, manifest inspection, permission denial tests and extension logs. |
| [`distribution/`](distribution/README.md) | Local packages and optional, user-enabled third-party sources. No default remote store or account. |
| [`documentation/`](documentation/README.md) | Generated API reference, author guides and permission explanations. |

## Boundaries and dependencies

Depends on `core` facades from `security`, `privacy`, `ownership` and `customisation`. Gecko hosts the WebExtensions runtime and sandbox through a port in `engine/gecko/`. No extension receives unrestricted access by default.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
