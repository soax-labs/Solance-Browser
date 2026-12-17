# Engine Boundary (`engine/`)

Defines engine contracts and hosts the only code allowed to use Mozilla Gecko interfaces.

## Responsibilities

Engine-facing models for rendering, JavaScript, networking, navigation, history, storage, downloads, sessions, certificates and compatibility. The `gecko/` subtree implements contracts and applies domain policies at real hook points.

## Modules

| Module | Purpose |
| --- | --- |
| [`gecko/`](gecko/README.md) | Pinned Gecko boundary. Only code in this subtree may use Mozilla interfaces, XPCOM, WebIDL, privileged Gecko modules or preferences. |
| [`rendering/`](rendering/README.md) | Engine contracts for page rendering, view embedding and display lifecycle. Gecko implements them; Solance does not implement a renderer. |
| [`javascript/`](javascript/README.md) | SpiderMonkey-facing contracts for script execution and inspection through Gecko. No separately linked JavaScript engine. |
| [`networking/`](networking/README.md) | Networking contracts for requests, proxy, DNS, headers and policy decisions. Enforcement lives in `engine/gecko/integration`. |
| [`navigation/`](navigation/README.md) | Navigation commands, navigation state and load lifecycle behind a facade. |
| [`history/`](history/README.md) | Browsing history and visit models plus queries exposed through ports for ownership export. |
| [`storage/`](storage/README.md) | Engine-facing storage contracts for cookies, site data and quota. Gecko implements the adapter. |
| [`downloads/`](downloads/README.md) | Download model, lifecycle and destination handling behind a port owned by services. |
| [`sessions/`](sessions/README.md) | Tab, window and session-state contracts and restore model. |
| [`certificates/`](certificates/README.md) | Certificate error, override and validation-policy contracts around Gecko/NSS. |
| [`compatibility/`](compatibility/README.md) | Web compatibility controls, user-visible site overrides and version reporting contracts. No default browser spoofing. |

## Boundaries and dependencies

Domain modules depend on their own ports; `engine/gecko/` implements them. Only `engine/gecko/` may include Mozilla headers, call XPCOM/WebIDL or change Gecko preferences. Gecko is not linked by CMake.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
