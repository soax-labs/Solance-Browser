# Browser Interface (`interface/`)

Provides browser chrome pages, components and the design system through which users control the browser.

## Responsibilities

Shell and windows, navigation controls, address and search bars, tabs and tab groups, sidebar, bookmarks, history, downloads, extensions, settings, privacy dashboard, identity indicators, dialogs, menus, onboarding, shared components, design system, accessibility and interface assets.

## Modules

| Module | Purpose |
| --- | --- |
| [`shell/`](shell/README.md) | Top-level browser shell hosting chrome pages, windows and global UI regions. |
| [`window/`](window/README.md) | Window chrome, titlebar, window controls and platform window integration. |
| [`navigation/`](navigation/README.md) | Back, forward, reload, stop, home and navigation state controls. |
| [`address-bar/`](address-bar/README.md) | Address entry, security and identity indicators, site controls and autocomplete presentation. |
| [`search-bar/`](search-bar/README.md) | Search entry and provider selection. No remote suggestions unless the user enabled them. |
| [`tabs/`](tabs/README.md) | Tab strip, tab items, drag and drop, pinned state and tab context actions. |
| [`tab-groups/`](tab-groups/README.md) | Tab group UI, naming, collapse and workspace association. |
| [`sidebar/`](sidebar/README.md) | Sidebar host, panel placement, resizing and panel registry. |
| [`bookmarks/`](bookmarks/README.md) | Bookmarks toolbar, menus, editor and import/export entry points. |
| [`history/`](history/README.md) | History library, search, clear-range controls and private-data boundaries. |
| [`downloads/`](downloads/README.md) | Download panel, progress, open/reveal actions and privacy warnings. |
| [`extensions/`](extensions/README.md) | Extension manager pages for inventory, permissions, updates, removal and sources. |
| [`settings/`](settings/README.md) | Settings pages for general, privacy, appearance, extensions, ownership and advanced configuration. |
| [`privacy-dashboard/`](privacy-dashboard/README.md) | Local privacy dashboard UI showing policy events and site-data summaries. |
| [`identity-indicators/`](identity-indicators/README.md) | Site identity, TLS, permission, container and privacy state indicators in chrome. |
| [`notifications/`](notifications/README.md) | In-product notices, permission prompts and non-blocking diagnostics. |
| [`dialogs/`](dialogs/README.md) | Modal dialogs for confirmation, import, deletion, permission and error flows. |
| [`menus/`](menus/README.md) | Application, toolbar, tab and context menu presentation backed by a command registry. |
| [`onboarding/`](onboarding/README.md) | First-run setup: search choice, privacy preset, import offer and optional sync. Skippable and offline-capable. |
| [`components/`](components/README.md) | Reusable UI building blocks such as buttons, inputs, tabs, cards and dialogs. |
| [`design-system/`](design-system/README.md) | Token schema, component contracts, colour and typography rules, and accessibility baselines. |
| [`accessibility/`](accessibility/README.md) | Keyboard navigation, focus order, screen-reader semantics, contrast and reduced-motion behaviour in chrome UI. |
| [`resources/`](resources/README.md) | Chrome-specific strings, images and styles that are not shared brand assets. |

## Boundaries and dependencies

Depends on `core`, domain facades and `engine` contracts. It never imports `engine/gecko/` internals, opens profile files directly or exposes privileged DOM to web content. Components consume design tokens, not hard-coded values.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
