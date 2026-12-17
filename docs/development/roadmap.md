# Development Roadmap

**Status:** M0 (layout phase) is complete as a scaffold: the validator, configure-only
CMake check and scaffold CTest pass. All browser milestones M1 and later are not
started. A browser milestone is complete only when its exit criteria are verified
with real code and tests. Documents alone do not close a milestone.

## M0 — Architecture and layout

**Goal:** establish the repository architecture, boundaries, schemas and open
decisions before writing browser functionality.

Work:

- create the directory tree, README coverage and root project files;
- write the architecture, privacy, ownership, security, customisation and
  extension design documents;
- create ADRs for the baseline decisions;
- define configuration, privacy-preset and theme schemas with defaults;
- add the scaffold validator and configure-only CMake/CI foundation.

Exit criteria:

- all required directories exist and are explained;
- every non-hidden directory has a README;
- JSON schemas and defaults validate;
- the scaffold validator passes;
- no fake browser implementation exists;
- open decisions and Gecko limitations are recorded.

**State:** complete for the layout phase. The scaffold validator passes, the
configure-only CMake check passes and CTest runs the validator. No browser
functionality exists.

## M1 — Gecko feasibility proof

**Goal:** prove the source-overlay approach before building product features.

Work:

- choose and pin a Gecko revision and write the baseline ADR;
- build Gecko on Windows, Linux and macOS with a minimal Solance identity;
- open a minimal Solance browser chrome window and load a web page;
- expose one C++ host service to privileged chrome, one generic Gecko setting
  applied from validated configuration, and one request/header hook;
- verify profile startup/shutdown and process boundaries;
- audit default network-capable features and produce an endpoint inventory;
- confirm the exact Gecko interfaces and upstream changes needed for each
  privacy surface.

Exit criteria:

- a reproducible overlay build with documented commands and toolchains;
- a page renders in Solance chrome with Solance process isolation unchanged;
- the data bridge, config mapping and one policy hook work end to end;
- the upstream-modification list in `gecko-integration.md` is corrected against
  the real revision;
- no undocumented remote request occurs at startup or idle.

Depends on: M0. This is the highest-risk milestone.

## M2 — Core runtime, configuration and shell

**Goal:** make the host foundation real.

Work:

- implement configuration layers, schema validation, policy locks, atomic
  writes, migrations, invalid-layer recovery and import/export;
- implement module registry, event bus, logging, error handling and diagnostics;
- implement profile root mapping and locking;
- build the shell window, settings foundation, onboarding and identity-neutral
  startup;
- add the dependency checker and host unit tests.

Exit criteria:

- global, profile and site layers resolve with tested precedence;
- corrupt layers are isolated and privacy-critical keys fail closed;
- migrations have round-trip and rollback tests;
- the browser starts offline with a clean profile and no account;
- dependency and formatting checks run in CI.

Depends on: M1.

## M3 — Privacy baseline

**Goal:** deliver the documented default privacy behaviour and honest
diagnostics.

Work:

- implement effective privacy policy and presets;
- wire tracker blocking, third-party storage isolation, cookie controls,
  permissions, referrer policy, HTTPS-first and network prefetch controls;
- implement per-site overrides and policy locks;
- implement local-only privacy dashboard events and clear-data categories;
- implement private-window boundaries and tests;
- add DNS/DoH settings and disclosure UI;
- mark remote safe-browsing and list updates as opt-in or unavailable until
  designed; never enable them by default.

Exit criteria:

- every control in `docs/privacy/defaults.md` is either implemented with tests
  or clearly marked unavailable in the UI;
- default startup/idle network inventory matches the docs;
- privacy regression tests pass against the pinned overlay;
- clear-data and private-browsing tests pass;
- no privacy claim exceeds the evidence.

Depends on: M2.

## M4 — Ownership and portability

**Goal:** make user data inspectable, portable, backupable and deletable without
an account.

Work:

- implement profile manager, custom profile root and locking;
- implement data inventory and class-aware export;
- implement documented formats and schema migrations;
- implement staged import, preview, rollback and tested Firefox/other-browser
  importers where feasible;
- implement backup/restore integrity checks;
- implement optional encryption through the secure-storage boundary;
- implement deletion levels and honest secure-erase messaging.

Exit criteria:

- export/import round-trips for supported classes pass on all platforms;
- malformed and malicious imports are rejected safely;
- restore handles partial backups and conflicts;
- profile deletion removes selected data and reports what remains;
- format documentation matches implementation.

Depends on: M2, M3 (for clear-data and privacy boundaries).

## M5 — Customisation

**Goal:** let users change the interface without rebuilding.

Work:

- implement theme engine, token resolution and accessibility precedence;
- implement theme package create/import/export/share/remove flows;
- implement layout, toolbar, tab, sidebar and workspace customisation;
- implement shortcut and gesture engines with conflict detection;
- implement configuration editor;
- implement constrained user styles; design and gate user scripts behind a
  separate security review.

Exit criteria:

- all theme and configuration schema rules are enforced;
- invalid/malicious packages are rejected safely;
- a user can install, apply, export and remove a theme offline;
- layout and shortcuts survive restart and can be reset;
- accessibility tests cover keyboard, contrast and reduced motion.

Depends on: M2, M3 for privacy-scoped site settings, M4 for package storage.

## M6 — Extensions

**Goal:** provide a permissioned extension platform without weakening privacy or
sandboxing.

Work:

- integrate Gecko WebExtensions host and manager UI;
- implement install, enable/disable, update, remove and local package flow;
- implement permission display, optional permissions, denial and revocation;
- implement compatibility checks against the pinned Gecko;
- define and implement the first reviewed Solance APIs only where needed;
- implement opt-in third-party sources and developer tools;
- add extension permission and sandbox regression tests.

Exit criteria:

- no extension receives a permission without user consent;
- revocation takes effect immediately;
- denied/missing permissions are handled without bypass;
- malicious manifests and packages fail safely;
- custom APIs have docs, versioning and security review.

Depends on: M2, M3, M4, M5 (themes/extensions interaction).

## M7 — Optional sync and external services

**Goal:** add remote capability only where the user chooses it.

Work:

- finalise sync format, end-to-end encryption, metadata minimisation and
  conflict resolution;
- implement provider contract, selective sync and provider removal;
- implement local identity and optional sign-in without making accounts
  mandatory;
- define search-provider setup with no default remote provider;
- define safe-browsing opt-in, remote list updates, password-manager integration
  and translation providers as separately disabled capabilities;
- implement explicit network disclosure and egress policy tests.

Exit criteria:

- local browser works fully with sync and all remote services disabled;
- removing a provider leaves local data intact;
- provider receives only selected data classes;
- every remote capability has documentation, consent and egress tests.

Depends on: M3, M4, M6.

## M8 — Hardening and release

**Goal:** produce installable, signed, supported releases.

Work:

- complete threat-model review and security audits;
- implement update verification, signing and release channels;
- implement packaging/installers for supported platforms;
- accessibility and performance certification against defined budgets;
- dependency and license audit;
- vulnerability reporting channel and incident process;
- release notes and user documentation.

Exit criteria:

- signed packages install, update and uninstall with documented data retention;
- update signature failure blocks install;
- all required CI gates pass on supported platforms;
- privacy/security claims are matched by tests and docs;
- no unresolved release-blocking decision remains.

Depends on: M1–M7.

## Cross-milestone work

- Keep `docs/architecture/module-catalog.md`, dependency map and READMEs in sync
  with code.
- Record every significant choice as an ADR.
- Replace "Planned" status with real status as files land.
- Delete or explicitly mark obsolete modules; do not keep empty placeholders.
