# Resources (`resources/`)

Holds bundled visual, typographic, localisation and manifest assets with reviewed licenses.

## Responsibilities

Icons, logos, fonts, images, illustrations, built-in themes, localisation strings, sounds and resource manifests.

## Modules

| Module | Purpose |
| --- | --- |
| [`icons/`](icons/README.md) | Toolbar, menu and status icons with license provenance. No icon binaries are shipped yet. |
| [`logos/`](logos/README.md) | Product logos and wordmarks. The final product name and trademark check are open decisions. |
| [`fonts/`](fonts/README.md) | Bundled fonts with reviewed licenses, if any. System fonts remain the default. |
| [`images/`](images/README.md) | Static images for built-in pages and illustrations. No remote images. |
| [`illustrations/`](illustrations/README.md) | Illustrations for onboarding, empty states and diagnostics, with license provenance. |
| [`themes/`](themes/README.md) | Built-in light and dark theme definitions using the Theme API tokens. |
| [`localisation/`](localisation/README.md) | Localised strings, locale metadata and translation source files. No machine translation upload by default. |
| [`sounds/`](sounds/README.md) | Optional UI sounds with license provenance. No sound is enabled or shipped by default. |
| [`manifests/`](manifests/README.md) | Inventories of bundled resources with license and provenance data, required before assets ship. |

## Boundaries and dependencies

Assets are static data owned by the installation, not user data. No web fonts or remote resources at runtime. Every binary or font needs license provenance before inclusion; no assets are shipped in the layout phase.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
