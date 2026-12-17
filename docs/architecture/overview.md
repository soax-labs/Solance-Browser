# Architecture Overview

**Status:** design baseline for the layout phase. No runtime component described
here is implemented yet.

## 1. Goals and non-goals

Solance is a distinct desktop browser product built on Gecko. It must reuse
Gecko for web-platform correctness and security, and add its own product
architecture around three non-negotiable principles:

1. **Privacy:** privacy decisions belong to the user, defaults are documented,
   and no telemetry or remote dependency is enabled silently.
2. **Ownership:** user data lives on the user's device, is portable, and can be
   exported, backed up and permanently deleted without an account.
3. **Freedom:** interface, layout, themes, shortcuts, scripts, styles,
   extensions and services can be changed without rebuilding the browser.

Non-goals for the architecture:

- Writing a new rendering, JavaScript, networking or sandbox engine.
- Providing a supported standalone Gecko embedding library; none exists for
  desktop (see [`gecko-integration.md`](gecko-integration.md)).
- Promising anonymity or complete fingerprinting resistance.
- Requiring a Solance account, cloud service or Solance-operated server for
  normal operation.

## 2. System context

Solance is a product overlay on a pinned Mozilla Gecko source tree. Gecko owns
web content loading, rendering, JavaScript execution, networking, storage,
process sandboxing and platform security primitives. Solance owns the product
shell, configuration, privacy policy, ownership features, customisation,
interface and extension policy around those primitives.

The process model follows Gecko. Product code must fit inside it and must not
weaken it:

| Process or context | Role | Product-code rule |
| --- | --- | --- |
| Parent/browser process | Window coordination, profile, privileged browser services, policy decisions | Trusted product services may run here only through reviewed interfaces |
| Content processes | Web pages and untrusted content | No product service code; sandbox must remain intact |
| Privileged browser chrome | Solance interface pages and components | Consumes explicit facades and ports; no arbitrary Gecko internals |
| Utility, GPU and socket processes | Gecko-managed isolation domains | Product code does not bypass Gecko isolation |
| Extension contexts | WebExtensions and extension pages | Sandboxed by Gecko; custom APIs go through audited API implementations |
| Development tools | Local diagnostics and inspection | Off by default where they expose data; never a remote backdoor |

Gecko's process boundaries and sandbox levels are upstream security controls.
Any proposal to change them requires a security review and an ADR.

## 3. Layers and dependency direction

```text
+---------------------------------------------------------------+
| app/            composition root and lifecycle orchestration  |
+---------------------------------------------------------------+
| interface/      browser chrome, pages, components             |
+---------------------------------------------------------------+
| domain/         privacy, security, ownership, customisation,  |
|                 extensions, services, account, sync, developer |
+---------------------------------------------------------------+
| core/           configuration, events, messaging, logging ... |
| platform/common platform contracts, no domain knowledge       |
+---------------------------------------------------------------+
| engine/         engine contracts + engine/gecko adapters      |
+---------------------------------------------------------------+
```

`engine/gecko/` is a special boundary, not a lower layer in the usual sense:

- Domain modules define what they need as ports or facade contracts. They do
  not import Mozilla headers, XPCOM interfaces, Gecko JavaScript modules or
  `engine/gecko/`.
- `engine/gecko/` implements those contracts and applies domain policy at the
  hook points where requests, storage, permissions and UI events occur.
- `interface/` consumes domain facades and engine facade contracts. It never
  calls Gecko internals directly.
- `app/` is the only composition root allowed to wire all subsystems together.

The allowed dependency edges and domain-to-domain exceptions are listed in
[`dependency-map.md`](dependency-map.md). Dependency cycles between subsystems
are forbidden. Within a subsystem, a cycle between two modules is also
forbidden.

## 4. Major design decisions

| Area | Decision | Record |
| --- | --- | --- |
| Gecko integration | Pinned source overlay built with `mach`, not a standalone embedded library | ADR-0001 |
| Build | CMake for Gecko-independent host tools; Mozilla build system for integrated product | ADR-0002 |
| Configuration | Versioned layered JSON with schemas and migrations | ADR-0003 |
| Ownership | Local-first profiles; sync optional and provider-based | ADR-0004 |
| Extensions | Gecko WebExtensions plus a separate, permissioned Solance API namespace | ADR-0005 |
| Privacy | Safe defaults, no hidden network activity, explicit opt-in for remote features | ADR-0006 |
| Customisation | Declarative packages and tokens; no rebuild and no executable theme code | ADR-0007 |
| License | MPL-2.0 | ADR-0008 |

## 5. Runtime flows

### 5.1 Startup

1. `app/main` obtains process arguments and creates `ApplicationContext`.
2. `app/bootstrap` runs dependency registration and startup checks. Checks are
   local: file permissions, profile lock, schema presence, extension state.
3. Configuration layers are loaded and validated. A bad layer is isolated and
   reported; privacy-critical keys fail closed to documented defaults.
4. The Gecko embedding adapter initialises the engine and profile through the
   pinned Gecko startup path.
5. `interface/shell` attaches to the browser window. `app/lifecycle` restores a
   session only if the user's startup policy allows it.
6. No network request is required for startup. Remote services (updates, lists,
   search suggestions, sync, safe browsing) remain inactive unless configured
   and permitted by policy.

### 5.2 Navigation and privacy decision

1. Gecko asks a hook in `engine/gecko/integration` whether a request, cookie or
   storage access may proceed.
2. The adapter asks the privacy facade for a decision using the effective
   configuration and per-site rules.
3. The result is one of: allow, block, partition/isolate, or modify request
   metadata. The adapter applies it with existing Gecko mechanisms.
4. The decision can produce a local privacy-dashboard event if the user enabled
   local diagnostics. It is never uploaded.
5. If policy evaluation fails, privacy-critical paths use the stricter safe
   fallback and write a local error. They do not silently disable protection.

### 5.3 Configuration change

1. A user interface or extension calls the configuration API.
2. The API validates the layer against the versioned schema and policy locks.
3. Valid changes are written atomically. Invalid changes are rejected with a
   diagnostic and do not alter the active configuration.
4. The event system publishes a typed change. Engine adapters apply affected
   values through supported Gecko APIs or preferences.
5. Export and import use the same schema. Passwords, tokens and keys are not
   stored in configuration files.

### 5.4 Data export and deletion

1. `ownership` builds a manifest of user-owned data classes for the selected
   profile.
2. Data adapters collect each class through documented interfaces. Cache and
   temporary files are excluded unless the user explicitly selects them.
3. Export writes to a user-chosen location. Solance does not upload it.
4. Deletion distinguishes "remove from Solance" from "overwrite/purge". The
   limits of secure deletion on SSDs, copy-on-write file systems and backups
   must be stated truthfully in the UI.

### 5.5 Extensions

1. `extensions/manager` validates the package, manifest and compatibility
   before installation.
2. Permissions are shown before install and before any permission increase.
   Nothing beyond the declared, granted set is available.
3. Gecko's WebExtensions runtime hosts the extension in its sandbox.
4. Solance-specific APIs exist only as reviewed API implementations that check
   granted permissions. Extensions never receive direct XPCOM access.

## 6. Failure and trust rules

- **Fail closed for privacy:** invalid or missing privacy policy data must not
  result in weaker protection than the documented default.
- **Fail visibly for security:** signature, integrity or update-verification
  failures block the action and show a diagnostic.
- **Isolate bad configuration:** one invalid layer or site override must not
  discard other valid layers.
- **No silent remote fallback:** no subsystem may contact a remote service after
  an error unless that service was already enabled and disclosed.
- **Local diagnostics first:** logs and privacy statistics stay local by
  default. Export is an explicit user action.
- **Least privilege:** each process, extension and component gets only the
  capabilities it needs.

## 7. Status

| Element | Status | Notes |
| --- | --- | --- |
| Directory architecture, READMEs, ADRs, schemas and defaults | Scaffold | Created in the layout phase |
| Scaffold validator | Implemented | Checks paths, README coverage and JSON schemas |
| Configure-only CMake foundation | Scaffold | Configure and scaffold CTest pass; no C++ target and no Gecko overlay build exist |
| Browser runtime, UI, privacy enforcement, Gecko adapters | Planned | No source implementation exists |
| Gecko overlay and upstream changes | Planned | Requires the M1 proof of concept |

See [`../development/roadmap.md`](../development/roadmap.md) for delivery order
and [`../development/unresolved-decisions.md`](../development/unresolved-decisions.md)
for open technical decisions.
