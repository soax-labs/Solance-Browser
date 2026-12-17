# Privacy (`privacy/`)

Turns the user's privacy choices into documented policy decisions and local diagnostics.

## Responsibilities

Tracker blocking policy, third-party storage and cookies, fingerprinting protection, permissions, referrer policy, network and DNS privacy, opt-in secure browsing, telemetry controls, presets, site isolation expectations, local dashboard data and privacy policy files.

## Modules

| Module | Purpose |
| --- | --- |
| [`privacy-manager/`](privacy-manager/README.md) | Public privacy facade and coordination of effective policy, presets and site rules. |
| [`tracker-protection/`](tracker-protection/README.md) | Tracker categories, list metadata and allow/block decisions using bundled lists by default. |
| [`fingerprinting-protection/`](fingerprinting-protection/README.md) | Fingerprinting-protection modes, normalization scope and documented compatibility overrides. Never promises complete protection. |
| [`cookie-management/`](cookie-management/README.md) | Cookie and site-data policy, session policy and clear-on-exit categories. |
| [`third-party-storage/`](third-party-storage/README.md) | Partitioning expectations, policy and verification tests for third-party storage isolation. |
| [`permission-management/`](permission-management/README.md) | Default permission policy, third-party prompt blocking, site grants and revocation rules. |
| [`referrer-control/`](referrer-control/README.md) | Referrer policy selection and per-site overrides. |
| [`network-protection/`](network-protection/README.md) | HTTPS-first, speculative connection, prefetch and network privacy policy. |
| [`dns/`](dns/README.md) | Resolver selection model, DoH disclosure and leak expectations. No Solance resolver and no default DoH provider. |
| [`secure-browsing/`](secure-browsing/README.md) | Opt-in safe-browsing policy and provider disclosure. Remote checks are off by default. |
| [`telemetry-control/`](telemetry-control/README.md) | Telemetry mode enforcement, endpoint rules and local audit hooks. Remote telemetry is never silent. |
| [`privacy-presets/`](privacy-presets/README.md) | Semantics for shipped standard and strict presets and user-controlled custom mode. |
| [`privacy-dashboard/`](privacy-dashboard/README.md) | Local-only policy event model and site-data summary for the privacy dashboard interface. |
| [`site-isolation/`](site-isolation/README.md) | Expectations and verification tests for Gecko site-isolation behaviour across Solance windows. |
| [`policies/`](policies/README.md) | Privacy policy data, list provenance and policy-lock definitions. |

## Boundaries and dependencies

Depends on `core`, the `ownership` deletion port and policy ports implemented by `engine/gecko/`. It must not call Gecko or the interface. All defaults are documented in `docs/privacy/defaults.md`.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
