# Dependency and Integration Map

**Status:** design baseline for the layout phase. Rules are normative for future
code. Nothing in this map is implemented yet.

## 1. Dependency rules

1. Dependencies point toward abstractions and foundations, never upward.
2. A module may use only the public interface of a dependency, never its
   internals.
3. Cycles between top-level subsystems are forbidden. Cycles between modules in
   a subsystem are forbidden.
4. Only `engine/gecko/` may use Mozilla headers, XPCOM, WebIDL, privileged Gecko
   modules or Gecko preferences.
5. Domain modules depend on ports they define. `engine/gecko/` implements those
   ports and applies domain policy. This is the only allowed direction across
   the engine boundary.
6. `interface/` may use domain facades and `engine/` contract APIs. It must not
   import `engine/gecko/` internals, browser-profile storage or platform-native
   handles.
7. `app/` is the composition root. It may reference all subsystems for wiring
   and startup ordering.
8. `data/`, `resources/`, `docs/`, `integrations/`, `build/`, `tests/`,
   `tools/` and `packaging/` are not runtime modules. Runtime modules load their
   data through typed loaders and documented paths.
9. A new edge that is not listed here needs an ADR or a change to this document.

## 2. Layer diagram

```text
app/ -------------------------------------------------------------> wires everything
interface/ ------------------------------------> domain facades, engine contracts
privacy/ security/ ownership/ customisation/        domain modules
extensions/ services/ account/ sync/ developer/     (use core + declared facades)
core/ ------------------------------------------> platform/common
engine/gecko/ (Gecko-aware adapters) -----------> engine contracts, domain policy ports
platform/<os>/ ---------------------------------> platform/common
```

`engine/gecko/` appears above domain modules in the diagram only because it
implements their ports. Domain modules never include or call it. There is no
cycle: edges are `engine/gecko -> domain contracts`, not the reverse.

## 3. Allowed dependency matrix

Rows are consumers; columns are providers they may use.

| Consumer | Allowed providers | Notes |
| --- | --- | --- |
| `app` | `core`, `engine`, `platform`, all domain modules, `interface` | Composition root only; no business policy |
| `interface` | `core`, domain facades, `engine` contracts, `customisation` design-token API | No direct `engine/gecko`, profile files or native handles |
| `core` | `platform/common` | No domain or engine dependencies |
| `platform/<os>` | `platform/common` | Implements platform ports; no domain knowledge |
| `engine/*` (contracts and models) | `core` | Gecko-independent engine contracts and data models |
| `engine/gecko/*` | `engine/*`, `core`, domain policy facades and ports | Sole Gecko-aware boundary; applies policies through ports |
| `privacy` | `core`, `ownership` deletion port | No engine imports |
| `security` | `core` | No engine imports |
| `ownership` | `core`, `security` secure-storage facade | No engine imports; storage ports live here |
| `customisation` | `core`, `ownership` package-storage port | No executable theme code |
| `extensions` | `core`, `security`, `privacy`, `ownership`, `customisation` facades | Uses WebExtensions host port implemented by `engine/gecko` |
| `services` | `core`, `privacy`, `security`, `ownership` facades | External services only when enabled and disclosed |
| `account` | `core`, `security` secure-storage facade | Local identity first; no required remote account |
| `sync` | `core`, `ownership`, `account`, `security` facades | Sync is optional; providers implement a contract |
| `developer` | `core`, `privacy`, `security`, `ownership` facades | Local diagnostics; no hidden remote channel |
| `integrations/*` | None at runtime | Documents and metadata for external contracts; adapters live in the owning module |
| `build`, `tests`, `tools`, `packaging` | Development-time access to any public interface | Never shipped as runtime dependencies |

### Declared domain-to-domain facades

These are the only cross-domain facades allowed by the baseline:

| Facade owner | Facade | Consumers |
| --- | --- | --- |
| `ownership` | Deletion request and user-data inventory | `privacy`, `interface` via facade |
| `ownership` | Package storage for user customisations | `customisation`, `extensions` |
| `ownership` | Profile and data-class metadata | `interface`, `developer` |
| `security` | Secure-storage primitives | `ownership`, `account`, `sync`, `extensions` |
| `security` | Permission and integrity checks | `extensions`, `services`, `sync` |
| `privacy` | Effective privacy decision and policy events | `services`, `extensions`, `interface` |
| `customisation` | Resolved design tokens and layout data | `interface` |
| `account` | Local identity and optional sign-in provider contract | `sync`, `extensions` portals |

A module README that declares a dependency not listed here is a documentation
bug. Update this map in the same change.

## 4. Gecko integration map

The complete constraint analysis is in
[`gecko-integration.md`](gecko-integration.md). This table maps consumers to the
boundary that touches Gecko.

| Consumer | Gecko-facing boundary | Mechanism | Status |
| --- | --- | --- | --- |
| App startup | `engine/gecko/runtime`, `engine/gecko/embedding`, `engine/gecko/lifecycle` | Gecko application startup and shutdown through in-tree code | Planned |
| Browser window | `engine/gecko/integration` plus interface shell | Privileged Gecko chrome documents and browser window integration | Planned; upstream change likely |
| Navigation | `engine/navigation`, then `engine/gecko/integration` | Existing navigation and channel APIs plus policy hook | Planned |
| Privacy enforcement | `engine/gecko/integration` | Calls privacy decisions and applies existing Gecko controls or reviewed changes | Planned |
| Profiles | `engine/gecko/profiles` | Existing toolkit profile service and profile directories | Planned |
| Preferences mapping | `engine/gecko/preferences` | Adapts validated configuration to supported preferences and component settings | Planned |
| Permissions | `engine/gecko/permissions` | Existing permission manager and prompt routing | Planned |
| Storage, cookies, history, downloads, sessions | `engine/storage`, `engine/history`, `engine/downloads`, `engine/sessions`, `engine/gecko/integration` | Gecko services and privileged modules behind ports | Planned |
| Extensions | `extensions/runtime` plus `engine/gecko/integration` | Gecko WebExtensions runtime and in-tree API schemas | Planned |
| Certificates and TLS | `engine/certificates`, `engine/gecko/runtime` | Existing NSS and Gecko certificate handling | Planned |
| DNS and networking | `engine/networking`, `engine/gecko/integration` | Necko, TRR/DoH and configuration mapping | Planned |
| Updates and signing | `build/signing`, `packaging`, `engine/gecko/lifecycle` | Gecko update client with product channel configuration | Planned |

## 5. External integration boundaries

| External thing | Contract location | Default state |
| --- | --- | --- |
| Mozilla/Gecko source | `engine/gecko`, `integrations/mozilla` | Required build dependency; pinned and external |
| Search providers | `services/search`, `integrations/search-providers`, `interface/search-bar` | No remote provider selected without user choice |
| Password managers | `services/password-manager`, `integrations/password-managers` | Local manager only; external integration opt-in |
| Sync providers | `sync/providers`, `integrations/sync-providers` | Sync disabled |
| Operating systems | `platform/*`, `integrations/operating-systems` | Native adapters required |
| Remote services and lists | `integrations/external-services`, `privacy/policies` | Off or bundled only until explicitly enabled |

## 6. Verification

A dependency checker is planned for `tools/validators`. It must:

- parse include and import graphs for C++, Rust, TypeScript and JavaScript;
- reject forbidden edges from section 3;
- reject direct Mozilla includes outside `engine/gecko/`;
- run in CI before compilation.

No dependency checker exists yet. It is a roadmap item for M2, after the first
real modules have build targets.
