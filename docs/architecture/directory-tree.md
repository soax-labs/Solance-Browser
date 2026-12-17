# Complete Directory Tree

**Status:** generated from the current layout. Regenerate or edit it in the same change that adds or removes a module.

Every project directory contains a `README.md`, except the hidden `.github/` automation tree. README files are omitted below for readability, except at the root where the project README is listed. Build output (`out/`), caches, Git metadata and other tool caches are not shown. Empty unexplained directories are not allowed: a project directory must have an explanatory README.

```text
browser/
├── .github/
│   └── workflows/
│       └── scaffold.yml
├── account/
│   ├── accountless-mode/
│   ├── authentication/
│   ├── local-identity/
│   └── recovery/
├── app/
│   ├── bootstrap/
│   ├── lifecycle/
│   └── main/
│       ├── application.cpp
│       ├── application.hpp
│       ├── application_context.hpp
│       ├── main.cpp
│       ├── shutdown.cpp
│       └── startup.cpp
├── build/
│   ├── automation/
│   ├── cmake/
│   │   ├── SolanceGecko.cmake
│   │   ├── SolanceOptions.cmake
│   │   └── SolanceTests.cmake
│   ├── installers/
│   ├── packaging/
│   ├── scripts/
│   ├── signing/
│   └── toolchains/
├── core/
│   ├── capability-system/
│   ├── configuration/
│   ├── dependency-injection/
│   ├── diagnostics/
│   ├── error-handling/
│   ├── event-system/
│   ├── feature-flags/
│   ├── lifecycle/
│   ├── logging/
│   ├── messaging/
│   ├── module-registry/
│   ├── process/
│   └── runtime/
├── customisation/
│   ├── animation/
│   ├── appearance/
│   ├── colour-system/
│   ├── configuration-editor/
│   ├── context-menus/
│   ├── gestures/
│   ├── icon-system/
│   ├── keyboard-shortcuts/
│   ├── layout-engine/
│   ├── theme-engine/
│   ├── toolbar-customisation/
│   ├── typography/
│   ├── user-scripts/
│   ├── user-styles/
│   └── workspaces/
├── data/
│   ├── defaults/
│   │   ├── configuration.json
│   │   └── privacy-presets.json
│   ├── migrations/
│   ├── policies/
│   ├── schemas/
│   │   ├── configuration.schema.json
│   │   ├── privacy-preset.schema.json
│   │   └── theme.schema.json
│   ├── seed/
│   └── templates/
│       └── theme/
│           └── theme.json
├── developer/
│   ├── configuration-inspector/
│   ├── console/
│   ├── debugging/
│   ├── devtools/
│   ├── diagnostics/
│   ├── extension-development/
│   ├── inspector/
│   ├── network-monitor/
│   └── performance/
├── docs/
│   ├── api/
│   │   ├── configuration-api.md
│   │   └── theme-api.md
│   ├── architecture/
│   │   ├── data-boundaries.md
│   │   ├── dependency-map.md
│   │   ├── directory-tree.md
│   │   ├── gecko-integration.md
│   │   ├── module-catalog.md
│   │   ├── overview.md
│   │   └── security-model.md
│   ├── customisation/
│   │   └── architecture.md
│   ├── decisions/
│   │   ├── ADR-0001-gecko-overlay.md
│   │   ├── ADR-0002-build-split.md
│   │   ├── ADR-0003-configuration-format.md
│   │   ├── ADR-0004-local-first-sync.md
│   │   ├── ADR-0005-extension-architecture.md
│   │   ├── ADR-0006-privacy-defaults.md
│   │   ├── ADR-0007-customisation-packages.md
│   │   └── ADR-0008-license.md
│   ├── development/
│   │   ├── build-system.md
│   │   ├── roadmap.md
│   │   ├── testing-architecture.md
│   │   └── unresolved-decisions.md
│   ├── extensions/
│   │   ├── architecture.md
│   │   ├── compatibility.md
│   │   └── developer-guide.md
│   ├── ownership/
│   │   ├── architecture.md
│   │   └── formats.md
│   ├── privacy/
│   │   ├── architecture.md
│   │   └── defaults.md
│   ├── security/
│   │   ├── architecture.md
│   │   └── threat-model.md
│   ├── troubleshooting/
│   └── user-guides/
├── engine/
│   ├── certificates/
│   ├── compatibility/
│   ├── downloads/
│   ├── gecko/
│   │   ├── embedding/
│   │   ├── integration/
│   │   ├── interfaces/
│   │   ├── lifecycle/
│   │   ├── permissions/
│   │   ├── preferences/
│   │   ├── profiles/
│   │   └── runtime/
│   ├── history/
│   ├── javascript/
│   ├── navigation/
│   ├── networking/
│   ├── rendering/
│   ├── sessions/
│   └── storage/
├── extensions/
│   ├── api/
│   ├── compatibility/
│   ├── developer-tools/
│   ├── distribution/
│   ├── documentation/
│   ├── installation/
│   ├── lifecycle/
│   ├── manager/
│   ├── permissions/
│   ├── runtime/
│   └── sandbox/
├── integrations/
│   ├── external-services/
│   ├── mozilla/
│   ├── operating-systems/
│   ├── password-managers/
│   ├── search-providers/
│   └── sync-providers/
├── interface/
│   ├── accessibility/
│   ├── address-bar/
│   ├── bookmarks/
│   ├── components/
│   ├── design-system/
│   ├── dialogs/
│   ├── downloads/
│   ├── extensions/
│   ├── history/
│   ├── identity-indicators/
│   ├── menus/
│   ├── navigation/
│   ├── notifications/
│   ├── onboarding/
│   ├── privacy-dashboard/
│   ├── resources/
│   ├── search-bar/
│   ├── settings/
│   ├── shell/
│   ├── sidebar/
│   ├── tab-groups/
│   ├── tabs/
│   └── window/
├── ownership/
│   ├── backup/
│   ├── data-export/
│   ├── data-import/
│   ├── data-management/
│   ├── deletion/
│   ├── encryption/
│   ├── local-first/
│   ├── portability/
│   ├── profile-management/
│   ├── restore/
│   ├── storage-management/
│   └── sync/
├── packaging/
│   ├── distribution/
│   ├── linux/
│   ├── macos/
│   ├── release-notes/
│   ├── update-manifests/
│   └── windows/
├── platform/
│   ├── android/
│   ├── common/
│   ├── linux/
│   ├── macos/
│   └── windows/
├── privacy/
│   ├── cookie-management/
│   ├── dns/
│   ├── fingerprinting-protection/
│   ├── network-protection/
│   ├── permission-management/
│   ├── policies/
│   ├── privacy-dashboard/
│   ├── privacy-manager/
│   ├── privacy-presets/
│   ├── referrer-control/
│   ├── secure-browsing/
│   ├── site-isolation/
│   ├── telemetry-control/
│   ├── third-party-storage/
│   └── tracker-protection/
├── resources/
│   ├── fonts/
│   ├── icons/
│   ├── illustrations/
│   ├── images/
│   ├── localisation/
│   ├── logos/
│   ├── manifests/
│   ├── sounds/
│   └── themes/
├── security/
│   ├── certificate-validation/
│   ├── content-security/
│   ├── credential-protection/
│   ├── extension-security/
│   ├── integrity/
│   ├── process-isolation/
│   ├── sandbox/
│   ├── secure-storage/
│   ├── security-auditing/
│   ├── threat-management/
│   ├── update-verification/
│   └── vulnerability-management/
├── services/
│   ├── accessibility/
│   ├── autofill/
│   ├── bookmarks/
│   ├── clipboard/
│   ├── downloads/
│   ├── media/
│   ├── notifications/
│   ├── password-manager/
│   ├── reading-mode/
│   ├── search/
│   ├── spellcheck/
│   ├── translation/
│   └── web-apps/
├── sync/
│   ├── conflict-resolution/
│   ├── encryption/
│   ├── providers/
│   ├── selective-sync/
│   ├── sync-settings/
│   └── synchronisation/
├── tests/
│   ├── accessibility/
│   ├── compatibility/
│   ├── end-to-end/
│   ├── fixtures/
│   ├── integration/
│   ├── performance/
│   ├── portability/
│   ├── privacy/
│   ├── regression/
│   ├── security/
│   ├── system/
│   └── unit/
├── tools/
│   ├── build-tools/
│   ├── code-generation/
│   ├── developer-utilities/
│   ├── formatters/
│   ├── migration-tools/
│   ├── privacy-auditing/
│   ├── profile-tools/
│   └── validators/
│       ├── required_tree.json
│       ├── requirements.txt
│       └── validate_scaffold.py
├── .clang-format
├── .clang-tidy
├── .editorconfig
├── .gitignore
├── CMakeLists.txt
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── SECURITY.md
```

Counted below the root: 250 directories (including the hidden `.github/` automation tree) and 60 non-README files. Every counted project directory outside `.github/` has a README.

## How to read the tree

- Module purposes and dependencies are in [`module-catalog.md`](module-catalog.md).
- Allowed dependency edges are in [`dependency-map.md`](dependency-map.md).
- Current and planned files are distinguished in each module README. Browser implementation files are planned; only the scaffold validator and layout/data files exist.
