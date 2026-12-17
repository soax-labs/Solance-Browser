# Solance Browser

Solance is the working name for a privacy, ownership and freedom focused desktop
browser built on Mozilla Gecko. The project is distinct from Firefox in its
product architecture, interface, configuration, privacy controls and extension
ecosystem. It reuses Gecko instead of reimplementing web-platform features.

> **Current status: architecture layout only.**
> This repository contains the directory architecture, documentation, schemas,
> defaults and a configure-only build foundation. It does **not** contain a
> working browser, a Gecko checkout, Gecko patches or browser functionality.
> All browser subsystems are marked **Planned** until real code and tests land.
> Nothing here has been compiled as a browser yet.

## Principles

- **Privacy.** The user controls tracking protection, storage, fingerprinting
  exposure, permissions, referrals, DNS, network behaviour and telemetry.
  No telemetry, remote service or external data source is enabled silently.
- **Ownership.** Profiles, settings, bookmarks, history, extensions and
  customisations stay on the user's device. Accounts are never required.
  Export, backup, import and permanent deletion are core features.
- **Freedom.** Users can replace or disable almost every interface and
  behaviour feature without rebuilding the browser. Customisation is data, not
  a fork.

No feature may promise absolute anonymity or perfect fingerprinting
protection. Gecko and network observers have limits that this project cannot
remove.

## Repository map

This directory is the `browser/` project root from the architecture brief.

| Path | Purpose |
| --- | --- |
| `app/` | Process entry point, bootstrap and lifecycle composition |
| `core/` | Gecko-independent runtime services |
| `engine/` | Engine contracts and the Gecko integration boundary |
| `privacy/` | Privacy policy, presets, controls and diagnostics |
| `security/` | Sandbox policy, secure storage, integrity and auditing |
| `ownership/` | Profile data, portability, backup, restore and deletion |
| `customisation/` | Themes, layout, shortcuts, gestures, scripts and styles |
| `interface/` | Browser chrome, pages, components and design system |
| `extensions/` | WebExtensions integration and Solance extension APIs |
| `services/` | Search, translation, autofill, bookmarks, downloads and more |
| `account/` | Local identity and accountless operation |
| `sync/` | Optional, replaceable sync providers |
| `developer/` | Diagnostics, inspection and extension development tools |
| `platform/` | Cross-platform adapters for Windows, Linux, macOS and Android |
| `data/` | Schemas, defaults, migrations, policies, templates and seed data |
| `resources/` | Icons, themes, localisation, fonts and media assets |
| `integrations/` | External service and operating-system integration contracts |
| `build/` | CMake helpers, toolchains, packaging, signing and automation |
| `tests/` | Cross-subsystem test suites and fixtures |
| `docs/` | Architecture, decisions, API and user documentation |
| `tools/` | Validators, generators, migration and privacy-audit utilities |
| `packaging/` | Platform package definitions, update manifests and release notes |
| `.github/` | Continuous integration for the layout foundation |

## Architecture in brief

- **Language:** C++20 for host and engine-side components, Rust where Gecko
  requires it, TypeScript/JavaScript for privileged and frontend interfaces, CSS
  for styling, Python for development utilities.
- **Engine:** Mozilla Gecko, SpiderMonkey and Gecko networking, sandboxing and
  security infrastructure. The project does **not** reimplement these.
- **Integration:** Gecko has no supported desktop embedding API. The baseline is
  a pinned Gecko source overlay built with Mozilla's `mach` infrastructure. The
  CMake tree builds only Gecko-independent host tools and libraries. See
  [`docs/architecture/gecko-integration.md`](docs/architecture/gecko-integration.md).
- **Separation:** domain subsystems never call Gecko directly. Only
  `engine/gecko/` adapters are allowed to use Mozilla interfaces.
- **Configuration:** versioned JSON with schema validation, migrations and
  explicit precedence: built-in defaults, global user, profile, workspace, site
  and session. See [`docs/api/configuration-api.md`](docs/api/configuration-api.md).

## Documentation

Start with:

1. [`docs/architecture/overview.md`](docs/architecture/overview.md) — system design and layers.
2. [`docs/architecture/directory-tree.md`](docs/architecture/directory-tree.md) — complete generated directory tree.
3. [`docs/architecture/dependency-map.md`](docs/architecture/dependency-map.md) — allowed dependencies and integration map.
4. [`docs/architecture/gecko-integration.md`](docs/architecture/gecko-integration.md) — Gecko requirements and limits.
5. [`docs/architecture/module-catalog.md`](docs/architecture/module-catalog.md) — every module with its purpose and dependencies.
6. [`docs/privacy/defaults.md`](docs/privacy/defaults.md) — documented privacy defaults.
7. [`docs/ownership/architecture.md`](docs/ownership/architecture.md) — data boundaries and portability.
8. [`docs/development/roadmap.md`](docs/development/roadmap.md) — phased delivery plan.
9. [`docs/development/unresolved-decisions.md`](docs/development/unresolved-decisions.md) — open questions and Gecko limits.
10. [`docs/decisions/README.md`](docs/decisions/README.md) — architecture decision records.

## Checks during the layout phase

The only executable check is the scaffold validator. It checks required paths,
README coverage, JSON syntax, schemas and defaults consistency.

```sh
python -m pip install -r tools/validators/requirements.txt
python tools/validators/validate_scaffold.py
```

A configure-only CMake project is provided. It defines no browser target. When
CMake is available:

```sh
cmake -S . -B out/build/default -DSOLANCE_ENABLE_GECKO=OFF
ctest --test-dir out/build/default --output-on-failure
```

Setting `-DSOLANCE_ENABLE_GECKO=ON` only validates the path in
`SOLANCE_GECKO_SRC`. It does not build Gecko and does not link `libxul`.

## Status vocabulary

- **Implemented:** real code exists and is covered by checks.
- **Scaffold:** documentation, schema or build metadata exists; no browser
  behaviour is implemented.
- **Planned:** design is recorded; no code exists.
- **Unresolved:** a decision is required before implementation.

## License

Mozilla Public License 2.0. See [`LICENSE`](LICENSE). The license choice is
recorded in [`ADR-0008`](docs/decisions/ADR-0008-license.md) and remains subject
to confirmation by the project owner.
