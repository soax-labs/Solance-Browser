# Module Catalog

**Status:** scaffold generated from the layout description. Update this file when modules or dependencies change. Planned modules have no implementation.

Columns: module path, purpose, main dependencies. See the parent README and `dependency-map.md` for boundary rules.

| Module | Purpose | Dependencies |
| --- | --- | --- |
| `app/` | Owns process entry, startup composition and application lifecycle. It wires subsystems together and holds no browser policy of its own. | See subsystem README |
| `core/` | Provides Gecko-independent runtime services used by every other subsystem. | See subsystem README |
| `engine/` | Defines engine contracts and hosts the only code allowed to use Mozilla Gecko interfaces. | See subsystem README |
| `privacy/` | Turns the user's privacy choices into documented policy decisions and local diagnostics. | See subsystem README |
| `security/` | Owns Solance-side security policy, reviews and primitives around Gecko's sandbox and cryptographic infrastructure. | See subsystem README |
| `ownership/` | Keeps user data local, inspectable, portable, backupable and permanently deletable without an account. | See subsystem README |
| `customisation/` | Lets users change appearance, layout, shortcuts, gestures, styles, scripts and workspaces without rebuilding the browser. | See subsystem README |
| `interface/` | Provides browser chrome pages, components and the design system through which users control the browser. | See subsystem README |
| `extensions/` | Manages extensions and defines the permissioned boundary between extensions and the browser. | See subsystem README |
| `services/` | Implements optional browser capabilities that sit above engine adapters and privacy policy. | See subsystem README |
| `account/` | Provides local identity and optional authentication without making an account mandatory. | See subsystem README |
| `sync/` | Synchronises selected data classes between devices when the user chooses to enable it. | See subsystem README |
| `developer/` | Provides local inspection, debugging and extension development tools without creating a hidden remote channel. | See subsystem README |
| `platform/` | Isolates operating-system differences behind narrow, testable adapters. | See subsystem README |
| `data/` | Holds versioned schemas, defaults, policies, templates and migration definitions that shape browser behaviour and user data. | See subsystem README |
| `resources/` | Holds bundled visual, typographic, localisation and manifest assets with reviewed licenses. | See subsystem README |
| `integrations/` | Documents contracts and metadata for Mozilla, search providers, password managers, sync providers, operating systems and external services. | See subsystem README |
| `build/` | Contains build-time tooling for the two-plane build: CMake host builds and the Mozilla mach overlay build. | See subsystem README |
| `tests/` | Holds test suites that span modules, platforms or privacy and security guarantees. | See subsystem README |
| `tools/` | Provides development-time utilities for generation, formatting, validation, migration, profile inspection, privacy auditing and builds. | See subsystem README |
| `packaging/` | Defines platform packages, distribution metadata, update manifests and release notes. | See subsystem README |
| `app/main/` | Process entry point, application object and application context. Planned files are main.cpp, application.cpp, application.hpp, startup.cpp, shutdown.cpp and application_context.hpp. | `app/bootstrap`, `core`, `interface/shell` (composition only) |
| `app/bootstrap/` | Startup checks, initialization order and dependency registry. It fails visibly and never contacts the network. | `core`, `platform`, configuration loader, `engine/gecko/runtime` |
| `app/lifecycle/` | Lifecycle manager, crash recovery and session restore orchestration across startup and shutdown. | `app/bootstrap`, `ownership`, `engine/sessions`, `engine/gecko/lifecycle` |
| `core/runtime/` | Process-wide runtime host, environment description and service table. | `platform/common`, `core/logging`, `core/error-handling` |
| `core/process/` | Process identity, single-instance coordination and process-boundary helpers. Gecko owns sandbox and process isolation. | `core/runtime`, `core/messaging`, `platform/common` |
| `core/lifecycle/` | Lifecycle phase contracts and ordered startup/shutdown hooks used by `app/lifecycle`. | `core/event-system`, `core/error-handling` |
| `core/dependency-injection/` | Service registration and resolution contracts with explicit lifetimes. No hidden global mutable state. | `core/error-handling`, `core/runtime` |
| `core/event-system/` | Typed local publish/subscribe events with payload ownership and error isolation. | `core/logging`, `core/error-handling` |
| `core/messaging/` | Typed local IPC message envelopes and validation between allowed process or context boundaries. | `core/process`, `core/error-handling` |
| `core/configuration/` | Layered configuration loading, merge, validation, policy locks, migration and change events. Public contract is in `docs/api/configuration-api.md`. | `core/error-handling`, `core/event-system`, `data` via typed loaders |
| `core/module-registry/` | Declarative registry of modules, capabilities and enablement state. No remote or dynamic code loading. | `core/dependency-injection`, `core/capability-system` |
| `core/capability-system/` | Capability descriptors and checks used to authorise internal interfaces and sensitive operations. | `core/error-handling`, `core/logging` |
| `core/feature-flags/` | Local compile-time and runtime flags for staged delivery. Never a remote experiment or tracking channel. | `core/configuration` |
| `core/error-handling/` | Error and result types, failure classes and diagnostic context that avoid silent failure. | C++ standard library only |
| `core/logging/` | Structured local logging with redaction, rotation and retention rules. No upload path. | `platform/common`, `core/error-handling` |
| `core/diagnostics/` | Local diagnostic snapshots and health checks that a user may inspect or explicitly export. | `core/logging`, `core/configuration`, `ownership` export port |
| `engine/gecko/` | Pinned Gecko boundary. Only code in this subtree may use Mozilla interfaces, XPCOM, WebIDL, privileged Gecko modules or preferences. | `engine` contracts, `core` and domain policy ports. Gecko source is external. |
| `engine/gecko/integration/` | Gecko-facing adapters, hook points and reviewed upstream changes that apply privacy, security, ownership and extension policy. | `engine/gecko/interfaces`, `core`, policy facades from `privacy`, `security`, `ownership`, `customisation`, `extensions`, `services` |
| `engine/gecko/embedding/` | Minimal in-tree Gecko application startup and embedding glue for the pinned source overlay. This is not a standalone embedding API. | Pinned Gecko source, `engine/gecko/runtime` |
| `engine/gecko/runtime/` | Gecko runtime handle, main-loop integration, process type and shutdown hooks. | `engine/gecko/embedding`, `core/runtime`, `core/lifecycle` |
| `engine/gecko/lifecycle/` | Product startup, shutdown, restart and update hand-off inside the Gecko application. | `engine/gecko/runtime`, `app/lifecycle` |
| `engine/gecko/preferences/` | Default Gecko preference values and mapping from validated Solance configuration to supported Gecko preferences or component settings. | `core/configuration`, `engine/gecko/interfaces` |
| `engine/gecko/profiles/` | Integration with the Gecko toolkit profile service, profile directories, locks and startup paths. | `ownership/profile-management`, existing Gecko profile service |
| `engine/gecko/permissions/` | Integration with Gecko permission storage, principals and prompt routing for the permission facade. | `privacy/permission-management`, `engine/gecko/interfaces` |
| `engine/gecko/interfaces/` | Internal contracts and representative mapping between Gecko-facing adapters and the rest of the engine layer. Names must be verified at the pinned revision. | `engine/gecko`, `core` |
| `engine/rendering/` | Engine contracts for page rendering, view embedding and display lifecycle. Gecko implements them; Solance does not implement a renderer. | `core`, `engine/gecko/embedding` port |
| `engine/javascript/` | SpiderMonkey-facing contracts for script execution and inspection through Gecko. No separately linked JavaScript engine. | `core`, `engine` ports |
| `engine/networking/` | Networking contracts for requests, proxy, DNS, headers and policy decisions. Enforcement lives in `engine/gecko/integration`. | `core`, `privacy` policy port |
| `engine/navigation/` | Navigation commands, navigation state and load lifecycle behind a facade. | `core`, `engine/networking`, Gecko adapter port |
| `engine/history/` | Browsing history and visit models plus queries exposed through ports for ownership export. | `core`, `ownership` data port |
| `engine/storage/` | Engine-facing storage contracts for cookies, site data and quota. Gecko implements the adapter. | `core`, `privacy` policy port |
| `engine/downloads/` | Download model, lifecycle and destination handling behind a port owned by services. | `core`, `services/downloads` |
| `engine/sessions/` | Tab, window and session-state contracts and restore model. | `core`, `ownership` data port |
| `engine/certificates/` | Certificate error, override and validation-policy contracts around Gecko/NSS. | `core`, `security/certificate-validation` |
| `engine/compatibility/` | Web compatibility controls, user-visible site overrides and version reporting contracts. No default browser spoofing. | `core`, `privacy` site policy port |
| `privacy/privacy-manager/` | Public privacy facade and coordination of effective policy, presets and site rules. | `core/configuration`, other privacy modules, policy ports |
| `privacy/tracker-protection/` | Tracker categories, list metadata and allow/block decisions using bundled lists by default. | `privacy/privacy-manager`, `engine/gecko/integration` port |
| `privacy/fingerprinting-protection/` | Fingerprinting-protection modes, normalization scope and documented compatibility overrides. Never promises complete protection. | `privacy/privacy-manager`, `engine/gecko/integration` port |
| `privacy/cookie-management/` | Cookie and site-data policy, session policy and clear-on-exit categories. | `privacy/privacy-manager`, `ownership/deletion`, storage port |
| `privacy/third-party-storage/` | Partitioning expectations, policy and verification tests for third-party storage isolation. | `privacy/privacy-manager`, storage port |
| `privacy/permission-management/` | Default permission policy, third-party prompt blocking, site grants and revocation rules. | `privacy/privacy-manager`, `engine/gecko/permissions` |
| `privacy/referrer-control/` | Referrer policy selection and per-site overrides. | `privacy/privacy-manager` |
| `privacy/network-protection/` | HTTPS-first, speculative connection, prefetch and network privacy policy. | `privacy/privacy-manager`, networking port |
| `privacy/dns/` | Resolver selection model, DoH disclosure and leak expectations. No Solance resolver and no default DoH provider. | `privacy/privacy-manager`, `engine/networking` port |
| `privacy/secure-browsing/` | Opt-in safe-browsing policy and provider disclosure. Remote checks are off by default. | `privacy/privacy-manager`, `integrations/external-services` |
| `privacy/telemetry-control/` | Telemetry mode enforcement, endpoint rules and local audit hooks. Remote telemetry is never silent. | `privacy/privacy-manager`, `core/diagnostics`, `core/logging` |
| `privacy/privacy-presets/` | Semantics for shipped standard and strict presets and user-controlled custom mode. | `privacy/privacy-manager`, `data/defaults` |
| `privacy/privacy-dashboard/` | Local-only policy event model and site-data summary for the privacy dashboard interface. | `privacy/privacy-manager`, `ownership/data-management`, local storage port |
| `privacy/site-isolation/` | Expectations and verification tests for Gecko site-isolation behaviour across Solance windows. | `privacy/privacy-manager`, engine tests |
| `privacy/policies/` | Privacy policy data, list provenance and policy-lock definitions. | `core/configuration`, `data/policies` |
| `security/sandbox/` | Documents and tests Solance's use of Gecko sandbox levels. Solance does not implement a sandbox. | `core`, Gecko adapter tests |
| `security/process-isolation/` | Verifies product services respect Gecko process boundaries and expose no privileged handles to content. | `core/process`, Gecko tests |
| `security/certificate-validation/` | Certificate error and override policy, revocation-check policy and downgrade protection rules around Gecko/NSS. | `engine/certificates`, `core` |
| `security/secure-storage/` | Key storage and encryption primitives for profile, backup, account and sync secrets. Backend is an open decision. | `core`, platform/NSS secure storage; no custom cipher |
| `security/credential-protection/` | Origin checks, capture, autofill, reveal, copy and export rules for saved credentials. | `services/password-manager`, `security/secure-storage` |
| `security/content-security/` | CSP and isolation rules for privileged Solance pages and safe rendering of untrusted values. | `interface/shell`, Gecko chrome policy |
| `security/extension-security/` | Security review rules, package checks and API capability verification for extensions. | `extensions/permissions`, `extensions/sandbox` |
| `security/update-verification/` | Signature and integrity verification requirements for updates and installable packages. | `build/signing`, `packaging/update-manifests` |
| `security/integrity/` | Integrity checks for shipped resources, themes and critical data against tampering or corruption. | `core`, `ownership/data-management` |
| `security/threat-management/` | Maintains the threat model, abuse cases and security review triggers. | `docs/security`, all subsystems via review |
| `security/security-auditing/` | Local security audit records, checklists and review tooling. Never uploaded automatically. | `core/logging`, `core/diagnostics` |
| `security/vulnerability-management/` | Tracks reports, coordinates fixes and disclosure, and works with upstream Mozilla on Gecko issues. | Maintainers, external reporting channel (open) |
| `ownership/data-management/` | Data-class inventory, metadata and safe access boundaries for user-owned data. | `core`, `ownership/storage-management` |
| `ownership/profile-management/` | Profile discovery, creation, naming, locking, switching, repair and boundary enforcement. | `core`, `ownership/local-first`, platform paths |
| `ownership/data-export/` | Class-based export manifest, staging, integrity checks and atomic output. | `ownership/data-management`, class adapters, `core/diagnostics` |
| `ownership/data-import/` | Staged import, format detection, validation, preview, rollback and cross-browser adapters. | `ownership/data-management`, `ownership/storage-management` |
| `ownership/portability/` | Documented formats, version compatibility and cross-platform profile portability rules. | `ownership/data-export`, `ownership/data-import`, `data/migrations` |
| `ownership/backup/` | User-controlled backup creation, optional protection and destination handling. | `ownership/data-export`, `ownership/encryption` |
| `ownership/restore/` | Backup validation, staged restore, conflict handling and partial-class reporting. | `ownership/backup`, `ownership/data-import` |
| `ownership/local-first/` | Local-first guarantees, offline operation rules and accountless data access constraints. | `ownership/profile-management`, `core` |
| `ownership/encryption/` | User-facing encryption policy for profiles, exports and backups using secure-storage primitives. Recovery design is open. | `security/secure-storage`, `core/configuration` |
| `ownership/sync/` | Defines which local data classes may be exposed to optional sync and tracks local sync state. No transport or provider code. | `ownership/data-management`, `sync/sync-settings` contract |
| `ownership/storage-management/` | Profile, cache and runtime storage accounting, quota checks and safe file operations. | `core`, `platform/common` |
| `ownership/deletion/` | Class-aware deletion primitives, lock release, partial-failure reporting and honest secure-erase wording. | `ownership/profile-management`, `ownership/storage-management` |
| `customisation/theme-engine/` | Validates, resolves and applies declarative theme packages using the Theme API. Falls back safely on invalid themes. | `core/configuration`, `ownership` package-storage port, `data/schemas` |
| `customisation/appearance/` | Resolved appearance values for windows, toolbars, surfaces and built-in themes. | `customisation/theme-engine`, `customisation/colour-system` |
| `customisation/layout-engine/` | Declarative layout regions and placement rules for browser chrome and workspaces. | `core/configuration`, `interface/components` contracts |
| `customisation/typography/` | Font stacks, base size, text scaling and font asset handling. | `customisation/theme-engine`, `resources/fonts` |
| `customisation/colour-system/` | Colour roles, light/dark/system resolution and contrast checks. | `customisation/theme-engine` |
| `customisation/icon-system/` | Built-in and packaged icon sets, size rules and missing-icon fallbacks. No remote icon fetch. | `customisation/theme-engine`, `resources/icons` |
| `customisation/animation/` | Motion tokens, duration scaling and reduced-motion requirements. | `customisation/theme-engine`, platform accessibility port |
| `customisation/keyboard-shortcuts/` | Shortcut map, command binding, conflict detection, import, export and reset. | `core/configuration`, `interface` command registry |
| `customisation/gestures/` | Mouse gesture bindings and command mapping. Gestures are off until the user configures them. | `customisation/keyboard-shortcuts` command registry, `interface/shell` input port |
| `customisation/user-styles/` | Optional sandboxed CSS scoped to sites or supported chrome surfaces. | `ownership` package storage, interface style scope contract |
| `customisation/user-scripts/` | Optional constrained user scripts with separate warning, permission and sandbox design. Disabled by default. | `security`, `ownership`, content-script host port |
| `customisation/workspaces/` | Named groups of windows, tabs, layout and workspace settings with export rules. | `ownership` storage port, `core/configuration`, `interface/tab-groups` model |
| `customisation/toolbar-customisation/` | Toolbar item registry, placement, overflow and reset to default. | `customisation/layout-engine`, interface component registry |
| `customisation/context-menus/` | Menu item registry and user overrides for browser context menus. | `interface/menus`, `customisation/keyboard-shortcuts` commands |
| `customisation/configuration-editor/` | Graphical editor for validated configuration, shortcuts and layout with reset and export controls. | `core/configuration`, `customisation` facades |
| `interface/shell/` | Top-level browser shell hosting chrome pages, windows and global UI regions. | Domain facades, `engine` contracts, `interface/design-system` |
| `interface/window/` | Window chrome, titlebar, window controls and platform window integration. | `interface/shell`, `platform/common` UI port |
| `interface/navigation/` | Back, forward, reload, stop, home and navigation state controls. | `engine/navigation`, `interface/components` |
| `interface/address-bar/` | Address entry, security and identity indicators, site controls and autocomplete presentation. | `engine/navigation`, `privacy` facade, `interface/identity-indicators` |
| `interface/search-bar/` | Search entry and provider selection. No remote suggestions unless the user enabled them. | `services/search`, `core/configuration` |
| `interface/tabs/` | Tab strip, tab items, drag and drop, pinned state and tab context actions. | `engine/sessions`, `customisation` layout/tokens |
| `interface/tab-groups/` | Tab group UI, naming, collapse and workspace association. | `interface/tabs`, `customisation/workspaces` |
| `interface/sidebar/` | Sidebar host, panel placement, resizing and panel registry. | `interface/shell`, `customisation/layout-engine` |
| `interface/bookmarks/` | Bookmarks toolbar, menus, editor and import/export entry points. | `services/bookmarks`, `ownership/data-import` |
| `interface/history/` | History library, search, clear-range controls and private-data boundaries. | `services` history facade, `ownership/deletion` |
| `interface/downloads/` | Download panel, progress, open/reveal actions and privacy warnings. | `services/downloads`, `engine/downloads` |
| `interface/extensions/` | Extension manager pages for inventory, permissions, updates, removal and sources. | `extensions/manager`, `extensions/permissions` |
| `interface/settings/` | Settings pages for general, privacy, appearance, extensions, ownership and advanced configuration. | Domain facades, `core/configuration` |
| `interface/privacy-dashboard/` | Local privacy dashboard UI showing policy events and site-data summaries. | `privacy/privacy-dashboard`, `interface/components` |
| `interface/identity-indicators/` | Site identity, TLS, permission, container and privacy state indicators in chrome. | `security/certificate-validation`, `privacy` facade |
| `interface/notifications/` | In-product notices, permission prompts and non-blocking diagnostics. | `core/error-handling`, `interface/dialogs` |
| `interface/dialogs/` | Modal dialogs for confirmation, import, deletion, permission and error flows. | `interface/components`, `interface/notifications` |
| `interface/menus/` | Application, toolbar, tab and context menu presentation backed by a command registry. | `customisation/context-menus`, `interface/components` |
| `interface/onboarding/` | First-run setup: search choice, privacy preset, import offer and optional sync. Skippable and offline-capable. | `services/search`, `ownership/data-import`, `privacy/privacy-presets` |
| `interface/components/` | Reusable UI building blocks such as buttons, inputs, tabs, cards and dialogs. | `interface/design-system` tokens only |
| `interface/design-system/` | Token schema, component contracts, colour and typography rules, and accessibility baselines. | `customisation` token API; no domain logic |
| `interface/accessibility/` | Keyboard navigation, focus order, screen-reader semantics, contrast and reduced-motion behaviour in chrome UI. | `interface/components`, platform accessibility APIs |
| `interface/resources/` | Chrome-specific strings, images and styles that are not shared brand assets. | `resources`, `core/configuration` localisation |
| `extensions/api/` | Solance extension API definitions, schemas, versioning and permission declarations. Namespace and permission IDs are open. | `engine/gecko/integration` API implementation boundary, domain facades |
| `extensions/runtime/` | Bridge between Solance services and Gecko's WebExtensions host. | `extensions/api`, `engine/gecko/integration` |
| `extensions/manager/` | Installed extension inventory, enable/disable, settings, inspection and removal UI backing. | `extensions/lifecycle`, `extensions/permissions`, `interface/extensions` |
| `extensions/installation/` | Package validation, signature checks, compatibility preview, install, update and uninstall staging. | `extensions/compatibility`, `extensions/permissions`, `security/extension-security` |
| `extensions/permissions/` | Permission records, install prompts, optional permissions, grants, revocation and enforcement checks. | `core`, `security/extension-security` |
| `extensions/sandbox/` | Sandbox policy contract with Gecko and tests that extension contexts cannot reach privileged APIs. | `engine/gecko/integration`, `security/sandbox` |
| `extensions/lifecycle/` | Load, suspend, reload, disable, uninstall and profile-move behaviour for extensions. | `extensions/runtime`, `extensions/permissions` |
| `extensions/compatibility/` | Manifest, API, browser-version and permission compatibility checks with limitation reporting. | `extensions/api`, pinned Gecko API inventory |
| `extensions/developer-tools/` | Temporary local loading, manifest inspection, permission denial tests and extension logs. | `extensions/installation`, `developer/debugging` |
| `extensions/distribution/` | Local packages and optional, user-enabled third-party sources. No default remote store or account. | `extensions/installation`, `integrations/external-services` |
| `extensions/documentation/` | Generated API reference, author guides and permission explanations. | `extensions/api`, `docs/extensions` |
| `services/search/` | Search provider selection, query dispatch and provider privacy metadata. No preselected remote provider. | `core/configuration`, `privacy` facade, search-provider contract |
| `services/translation/` | Optional local or remote translation capability with explicit provider disclosure. | `privacy` facade, `integrations/external-services` |
| `services/autofill/` | Form and address autofill data, matching and user control. Sensitive fields require explicit rules. | `ownership` storage port, `security/secure-storage` |
| `services/password-manager/` | Local credential storage integration, capture, fill rules and optional external manager boundary. | `security/secure-storage`, `security/credential-protection` |
| `services/bookmarks/` | Bookmark model, folders, queries, import/export integration and validation. | `ownership` storage/export ports, `engine/gecko` Places port |
| `services/downloads/` | Download records, destination policy, history and clear/export rules. | `engine/downloads`, `ownership` data port |
| `services/reading-mode/` | Reader-mode eligibility, extraction presentation and local reading preferences. | `engine/rendering`, `privacy` site policy |
| `services/notifications/` | Browser notification service and permission checks. No remote notification push service by default. | `privacy/permission-management`, platform notification port |
| `services/clipboard/` | Clipboard read/write policy, permission checks and sensitive-data handling. | `privacy` facade, platform clipboard port |
| `services/accessibility/` | Backend accessibility services and platform accessibility integration beyond UI components. | `platform/common` accessibility port, `interface/accessibility` |
| `services/spellcheck/` | Spellcheck dictionaries, language selection and optional dictionary download policy. | `resources/localisation`, `privacy` facade |
| `services/media/` | Media controls, codec capability reporting and autoplay policy. Playback uses Gecko. | `engine/rendering` media port, `privacy` site policy |
| `services/web-apps/` | Optional installable-site and web-app metadata. Disabled unless the user installs a site. | `engine/navigation`, `ownership` storage port |
| `account/local-identity/` | Local profile identity and device labels that require no remote account. | `core`, `ownership/profile-management` |
| `account/authentication/` | Optional authentication flows for user-selected services, with no mandatory Solance account. | `account/local-identity`, `security/secure-storage` |
| `account/accountless-mode/` | Guarantees and tests that all normal features work with no account or sign-in. | `core`, `account/local-identity` |
| `account/recovery/` | Design for recovery of optional identity or sync access without weakening local ownership. Not yet specified. | `account/local-identity`, `security/secure-storage` |
| `sync/providers/` | Provider contract and adapter boundary for self-hosted, file-based or third-party sync transports. | `core`, `sync/encryption`, provider metadata |
| `sync/encryption/` | Encryption and key model for sync records, including metadata minimisation. End-to-end design is unresolved. | `security/secure-storage`, `sync/providers` contract |
| `sync/conflict-resolution/` | Deterministic conflict handling for offline edits and concurrent devices. | `sync/synchronisation` data model |
| `sync/synchronisation/` | Provider-neutral sync protocol, change tracking and transfer orchestration. Disabled until configured. | `sync/providers`, `ownership/sync`, `sync/conflict-resolution` |
| `sync/selective-sync/` | Per-data-class sync selection and enforcement so unselected data never leaves the device. | `ownership/sync`, `core/configuration` |
| `sync/sync-settings/` | User-facing sync configuration model, provider status and disable/remove semantics. | `core/configuration`, `sync/synchronisation` |
| `developer/devtools/` | Integration shell for browser developer tools, reusing Gecko devtools where possible. | `engine/gecko/integration` devtools port, `interface/shell` |
| `developer/console/` | Browser and page console integration with local-only logging controls. | `developer/devtools`, `core/logging` |
| `developer/inspector/` | DOM, style and accessibility inspection UI backed by Gecko tools. | `developer/devtools`, `engine/rendering` |
| `developer/network-monitor/` | Request inspection with privacy-aware defaults and no automatic capture upload. | `developer/devtools`, `engine/networking` |
| `developer/performance/` | Performance recording and profiling views backed by Gecko where available. | `developer/devtools`, `engine/rendering` |
| `developer/diagnostics/` | Product diagnostics, event inspection and troubleshooting views. Separate from hidden telemetry. | `core/diagnostics`, `core/logging` |
| `developer/debugging/` | Breakpoints, script debugging and extension debugging UI backed by Gecko. | `developer/devtools`, `engine/javascript` |
| `developer/extension-development/` | Developer workflow for loading, inspecting and permission-testing local extensions. | `extensions/developer-tools`, `developer/diagnostics` |
| `developer/configuration-inspector/` | Read-only and controlled editor views showing effective configuration, source layers and policy locks. | `core/configuration`, `interface/settings` |
| `platform/common/` | Platform contracts for paths, permissions, secure storage handles, accessibility, notifications and process helpers. No domain knowledge. | C++20 standard library |
| `platform/windows/` | Windows implementation of platform contracts and packaging-specific runtime integration. | `platform/common` only |
| `platform/linux/` | Linux implementation of platform contracts, including desktop portal and keyring adapters where appropriate. | `platform/common` only |
| `platform/macos/` | macOS implementation of platform contracts, including keychain and application bundle conventions. | `platform/common` only |
| `platform/android/` | Android platform adapters if Android is included in scope. GeckoView would be the only viable engine path; scope is undecided. | `platform/common` only; scope decision D-004 |
| `data/schemas/` | JSON Schema files for configuration, privacy presets and theme manifests, plus future user-data formats. | No runtime dependencies; validated by tools/validators |
| `data/migrations/` | Ordered, tested configuration and data-format migrations. No migration is implemented yet. | `data/schemas`, future `core/configuration` loader |
| `data/defaults/` | Shipped safe defaults for configuration and privacy presets. Changing a default requires review. | `data/schemas`, `docs/privacy/defaults.md` |
| `data/policies/` | Policy templates and policy-lock data, with provenance. No remote policy fetch by default. | `data/schemas`, `privacy/policies` |
| `data/templates/` | Starter files users can copy and edit, currently a theme package template. | `data/schemas`, `docs/api/theme-api.md` |
| `data/seed/` | Placeholder for intentional initial data shipped with a new profile. Empty by default; no seed data is defined. | `ownership/profile-management` |
| `resources/icons/` | Toolbar, menu and status icons with license provenance. No icon binaries are shipped yet. | `interface/icon-system` consumers, `resources/manifests` |
| `resources/logos/` | Product logos and wordmarks. The final product name and trademark check are open decisions. | `resources/manifests` |
| `resources/fonts/` | Bundled fonts with reviewed licenses, if any. System fonts remain the default. | `resources/manifests`, `customisation/typography` |
| `resources/images/` | Static images for built-in pages and illustrations. No remote images. | `resources/manifests` |
| `resources/illustrations/` | Illustrations for onboarding, empty states and diagnostics, with license provenance. | `resources/manifests` |
| `resources/themes/` | Built-in light and dark theme definitions using the Theme API tokens. | `data/schemas/theme.schema.json`, `customisation/theme-engine` |
| `resources/localisation/` | Localised strings, locale metadata and translation source files. No machine translation upload by default. | `resources/manifests`, `interface/resources` |
| `resources/sounds/` | Optional UI sounds with license provenance. No sound is enabled or shipped by default. | `resources/manifests` |
| `resources/manifests/` | Inventories of bundled resources with license and provenance data, required before assets ship. | No runtime dependencies |
| `integrations/mozilla/` | Notes and contracts for the pinned Gecko source, compatibility surfaces, upstream contacts and patch tracking. | `engine/gecko`, external pinned Gecko tree |
| `integrations/search-providers/` | Search provider descriptor format, privacy fields and opt-in rules. No provider is bundled as a remote default. | `services/search`, `data/schemas` descriptors |
| `integrations/password-managers/` | Optional external password-manager contracts and disclosure. Local manager is the default. | `services/password-manager`, `security/credential-protection` |
| `integrations/sync-providers/` | Provider capability descriptions, disclosure and conformance requirements for optional sync. | `sync/providers`, `sync/encryption` contract |
| `integrations/operating-systems/` | OS integration notes for file handlers, defaults, desktop portals, keychains and notifications. | `platform/*` adapters |
| `integrations/external-services/` | Registry format and reviews for any optional remote service, including data sent and default state. | `privacy` network inventory, `security` review |
| `build/cmake/` | CMake options, Gecko overlay path check and test registration helpers for Gecko-independent host builds. | CMake 3.28+, Python 3.10+ for validator tests. No Gecko link target. |
| `build/scripts/` | Build and development scripts for host builds and future overlay workflows. Keep scripts small, offline and documented. | CMake host tools, Python standard library |
| `build/toolchains/` | Pinned compiler, SDK and overlay toolchain requirements for each supported platform. Not defined yet. | Mozilla mach bootstrap, platform SDKs |
| `build/packaging/` | Build-time packaging helpers that assemble artifacts for `packaging/`. No signing keys in the repository. | `packaging/*`, platform packagers |
| `build/installers/` | Installer build definitions for supported platforms. Installer technology is not chosen yet. | `build/packaging`, `packaging/*` |
| `build/signing/` | Signing workflow definitions and verification hooks. Keys are external secrets and never committed. | `security/update-verification`, `packaging/update-manifests` |
| `build/automation/` | CI and release automation definitions other than the active GitHub workflow. Planned jobs stay absent until real targets exist. | `.github/workflows`, `build/scripts` |
| `tests/unit/` | Shared unit-test utilities and host-only tests that do not belong to a single module directory. | `core` public interfaces, CMake host plane |
| `tests/integration/` | Cross-subsystem integration tests and Gecko adapter tests against the pinned overlay. | Module public interfaces, real-overlay runner for `gecko` label |
| `tests/system/` | Packaged-browser startup, process, profile-lock and installation smoke tests. | Built overlay packages, controlled test profiles |
| `tests/end-to-end/` | User-level browser workflows across UI, engine and storage. Synthetic data only. | Built overlay, UI test harness (not chosen) |
| `tests/privacy/` | Privacy regression tests for defaults, presets, site overrides, clear-data, private windows, DNS, referral and network egress. | `privacy` facade, overlay network harness |
| `tests/security/` | Sandbox boundaries, permission denial, import fuzzing, signature failures and log redaction tests. | `security`, `extensions`, overlay where required |
| `tests/performance/` | Startup, memory, responsiveness and large-profile tests. Budgets must be defined before enforcing. | Built overlay, performance harness (planned) |
| `tests/compatibility/` | Web-platform and extension compatibility tests against the pinned Gecko revision. | Pinned Gecko, `extensions/compatibility` |
| `tests/accessibility/` | Keyboard, screen-reader, contrast, forced-colours and reduced-motion checks for browser chrome. | `interface`, platform accessibility test tooling |
| `tests/portability/` | Profile, export, backup and package portability across platforms and schema versions. | `ownership`, `core/configuration` |
| `tests/regression/` | Minimal reproductions for fixed bugs, each with a stable issue or regression identifier. | Affected module interfaces |
| `tests/fixtures/` | Synthetic configuration, profile, import, theme and extension fixtures with origin and license notes. | None at runtime; test-only data |
| `docs/user-guides/` | Planned end-user guides for privacy controls, profiles, export/import, customisation and extensions. | Published interface and documented defaults; none written yet |
| `docs/troubleshooting/` | Planned troubleshooting guides for startup, profiles, configuration recovery, extensions and privacy behaviour. | Module diagnostics and known limitations |
| `tools/code-generation/` | Future generators for schemas, API docs and repetitive module metadata. Must be deterministic and offline. | Python standard library, repository data files |
| `tools/formatters/` | Formatter configuration and wrappers for C++, TypeScript, Python and documentation when those languages land. | `.clang-format`, future language tooling |
| `tools/validators/` | Scaffold validator and its development-only dependency. Future validators cover dependencies, schemas, licenses and no-egress checks. | Python 3.10+, jsonschema (development only) |
| `tools/migration-tools/` | Inspection and dry-run helpers for configuration, profile and data-format migrations. | `data/migrations`, future `core/configuration` |
| `tools/profile-tools/` | Local profile inspection, export verification and fixture generation tools. They never upload data. | `ownership` formats and adapters |
| `tools/privacy-auditing/` | Local tools to audit network endpoints, defaults and privacy policy consistency. No telemetry endpoint. | `privacy`, overlay network tests |
| `tools/build-tools/` | Developer helpers for host builds and overlay workflows, without duplicating CMake or mach logic. | `build/cmake`, future overlay entry points |
| `tools/developer-utilities/` | Small shared developer helpers that do not fit another tools category, added only when needed. | Python standard library unless documented |
| `packaging/windows/` | Windows package definitions and installer metadata. Installer technology and signing are unresolved. | `build/packaging`, `build/installers`, `build/signing` |
| `packaging/linux/` | Linux package definitions, repository metadata and desktop-entry rules. Exact formats are unresolved. | `build/packaging`, `resources/manifests` |
| `packaging/macos/` | macOS application bundle, notarisation and package definitions. Apple developer identity is unresolved. | `build/packaging`, `build/signing` |
| `packaging/distribution/` | Release channels, distribution policy, update-source declaration and artifact naming. | `packaging/update-manifests`, `security/update-verification` |
| `packaging/update-manifests/` | Signed update metadata format, channel manifests and verification rules. Format is not designed yet. | `build/signing`, `security/update-verification` |
| `packaging/release-notes/` | Release-note templates and per-release notes covering privacy, security and data-format changes. | Release artifacts and ADRs |
| `data/templates/theme/` | Copyable minimal theme package with a valid `theme.json`. Users edit it locally; no build step is required. | `data/schemas/theme.schema.json`, `docs/api/theme-api.md` |
| `docs/` | Architecture, API, user and process documentation | None at runtime |
