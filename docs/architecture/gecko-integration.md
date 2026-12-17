# Gecko Integration and Limitations

**Status:** design baseline. No Gecko API usage has been compiled, tested or
verified against a pinned revision yet. Interface names below are
representative and must be confirmed in the chosen Gecko source tree.

## 1. The central constraint

Mozilla does **not** provide a supported public embedding API for Gecko on
desktop. GeckoView is the maintained embedding API for **Android** and is not a
desktop browser-shell API. Older desktop embedding approaches such as the Gecko
SDK and XULRunner are discontinued. `libxul` does not expose a stable ABI for
independent applications.

Therefore Solance does not treat Gecko as a third-party library that CMake can
find and link. A desktop browser built on Gecko is built **inside a Gecko source
tree**. This is the same general shape as building a Firefox-derived product:
the application shell, browser chrome, privileged modules and Gecko components
are compiled together by Mozilla's build system.

A third-party blog and Mozilla issue discussion confirm the same constraint:
desktop Gecko embedding currently looks like building a Firefox-based
application, not embedding a rendering widget. See section 8 for references.
The exact pinned revision is an open decision in
[`../development/unresolved-decisions.md`](../development/unresolved-decisions.md).

## 2. Baseline: pinned Gecko source overlay

The baseline architecture is:

- Pin a specific `mozilla-unified`/`mozilla-central` revision in project build
  metadata (not in this layout phase; the revision is an open decision).
- Keep the Gecko checkout **outside** this repository. Do not vendor it.
- Maintain Solance-specific engine integration as an overlay: new in-tree
  components, build configuration and a reviewed patch series where an existing
  extension point is missing.
- Build the integrated product with Mozilla's `mach` build system via an
  overlay-aware build entry point.
- Build Gecko-independent host libraries and development tools with CMake. They
  may share source and data with the product, but they do not link `libxul`.

Alternatives considered:

| Option | Why it is not the baseline |
| --- | --- |
| Embed `libxul` from a standalone C++ app | No stable public ABI or supported desktop embedding API; private symbols break on every Gecko update |
| GeckoView | Android-only embedding API; not a desktop shell |
| XULRunner or Gecko SDK | Discontinued |
| Fork with no sync process | Becomes unmaintainable and accumulates security debt |
| Chromium/WebKit engine | Violates the Gecko engine requirement |

This decision is recorded in [ADR-0001](../decisions/ADR-0001-gecko-overlay.md).

## 3. Integration surfaces

The following table separates **existing Gecko infrastructure** from
**Solance code** and **likely upstream changes**. "Existing" means the
capability exists in Firefox/Gecko; it does not mean it is a public, stable API
for external embedders.

| Capability | Existing Gecko surface (verify at pinned revision) | Solance integration work | Likely upstream modification |
| --- | --- | --- | --- |
| Browser window and chrome | Privileged browser chrome documents, DOM/WebIDL, XPCOM, chrome scripts | Solance shell UI, components and design system in `interface/` | Replace/redirect Firefox browser chrome and window bootstrap; product build config |
| JavaScript engine | SpiderMonkey through Gecko | None; reuse | None expected |
| Rendering and layout | Gecko layout, style, compositor | None; reuse | None expected |
| HTTP, cache, cookies, storage | Necko and Gecko storage components, channel and cookie interfaces (for example the `nsIChannel` family, cookie service and permission/principal APIs) | Policy decisions and UI; enforcement through `engine/gecko/` | Hooks may be needed where preferences alone cannot express a policy |
| Tracker protection | Gecko anti-tracking/tracking-protection components and list handling | Solance presets, list metadata, rules, local diagnostics | Custom presets and decision reporting may need component changes |
| Third-party storage | Gecko storage partitioning and cookie policy | Controls, per-site overrides, dashboard | Mainly existing mechanisms and policies; confirm coverage |
| Fingerprinting protection | Gecko anti-fingerprinting preferences/features | Presets and tests; truthful documentation of limits | Custom protections and diagnostics are likely to need upstream work |
| Permissions | Gecko permission manager, principal and prompt infrastructure | Solance prompt UI, per-site dashboard, policy | Prompt routing and revocation UX may need integration changes |
| DNS and DoH | Gecko DNS/TRR (DNS-over-HTTPS) and platform resolver support | DNS settings, resolver disclosure, tests | Full UI control may be limited to Gecko-supported modes |
| Profiles | Toolkit profile service and profile directories | Profile manager, ownership boundaries, export/import/backup/delete | Export hooks may be needed; profile lifecycle changes are high risk |
| History, bookmarks, sessions | Places and privileged session APIs | Solance ownership UI, export, restore | Data-format adapters; avoid schema forks |
| Downloads | Privileged download APIs | UI, ownership records, export rules | Minimal if existing APIs cover metadata |
| Certificates and TLS | NSS and Gecko certificate error/override UI | Solance certificate UI and policy | UI integration; crypto itself stays upstream |
| Extensions | WebExtensions framework, JSON API schemas and `ExtensionAPI` implementations | Permission model, manager UI, Solance APIs | New API definitions and possibly signing/install policy changes |
| Process sandboxing | Gecko content/utility process sandboxes | None; reuse | Avoid changes; any change needs security review |
| Crash reporting and telemetry | Gecko crash reporter and telemetry components | Off by default, local diagnostics, explicit consent UI | Build-time changes may be needed to guarantee no hidden submission |
| Updates | Gecko application update client | Release channel policy and verification UI | Product update configuration, signing and server endpoints |
| Search | Gecko search service, or Solance service implementation | Provider selection, no default remote provider, privacy rules | Provider integration may be custom or via existing search service |

Internal Gecko names are not an ABI contract. XPCOM interfaces, WebIDL
dictionaries, privileged JavaScript modules and preferences can be renamed,
removed or changed in semantics between revisions. Every adapter must be
version-locked to the pinned Gecko revision and covered by integration tests
against that revision.

## 4. What requires upstream Firefox/Gecko source modification

These are the expected modification areas. They are not yet implemented and
must be confirmed by the M1 proof of concept.

| ID | Area | Why a preference or extension is not enough | Coupling risk |
| --- | --- | --- | --- |
| U1 | Product build, branding, installer and application identity | The product must build and identify as Solance, not Firefox | Medium; follows Firefox build structure |
| U2 | Browser chrome and window bootstrap | A distinct interface requires replacing or overriding Firefox chrome, menus and onboarding | High; chrome code changes often |
| U3 | Privacy enforcement hooks | Per-site custom policies, preset semantics and local decision records may exceed existing preference controls | High; security-sensitive |
| U4 | Fingerprinting protection and reporting | Existing modes are limited and reporting is not designed for a Solance dashboard | High; web-compatibility sensitive |
| U5 | Permission prompt routing and revocation UI | Product-specific prompt UX and dashboard need to intercept permission flows | Medium to high |
| U6 | Extension API definitions and install/update policy | Custom Solance APIs require in-tree WebExtension schemas and `ExtensionAPI` code; local install rules may need changes | High; security-sensitive |
| U7 | Ownership export/import adapters | Unified, documented export of history, bookmarks, sessions and other data may need access not exposed by existing APIs | Medium; data-loss risk |
| U8 | Telemetry and crash submission removal or gating | A guarantee of no hidden collection needs build-time audit and control, not only a preference | Medium; must be regression-tested |
| U9 | Account and remote-service decoupling | Firefox features coupled to Mozilla accounts or services must not activate or fail into remote calls | Medium |
| U10 | Update channel, signing and release verification | Distinct product updates need own metadata and verification | High; supply-chain sensitive |
| U11 | Browser test harness and CI integration | Product-level integration tests must run inside the Gecko build | Medium |

Any patch must be small, documented, tested and tracked against the pinned
upstream revision. Patch files and overlay components belong under
`engine/gecko/integration/` once implementation starts.

## 5. Rules for Gecko-facing code

1. Only code in `engine/gecko/` may include Mozilla headers, call XPCOM
   interfaces, use privileged Gecko modules or change Mozilla preferences.
2. Other modules call `engine/` contract interfaces or their own ports.
3. No new dependency on private symbols when an XPCOM/WebIDL/WebExtension
   interface exists. If only a private symbol works, document the risk and use
   an upstream change instead where practical.
4. Permission and sandbox code never gets bypassed for convenience.
5. Every Gecko preference written by Solance must have an owner, documented
   default, validation rule and test. Preferences are implementation details,
   not the public configuration format.
6. No feature may claim a guarantee (for example "no IP leak" or "blocks all
   tracking") unless tests against the pinned revision demonstrate it and the
   limitations are documented.

## 6. Mapping Solance concepts to Gecko

| Solance concept | Gecko building block | Ownership in Solance |
| --- | --- | --- |
| Effective configuration | Validated configuration mapped to supported preferences and component settings | `core/configuration`; applied by `engine/gecko` |
| Privacy preset | Policy set translated to tracker, cookie, storage, referrer, DNS and permission controls | `privacy/` |
| Per-site override | Site-scoped configuration plus permission records | `privacy/` and `core/configuration` |
| Private window | Gecko private browsing session semantics | `interface/` and `engine/gecko` adapters |
| Profile | Gecko profile directory plus Solance ownership metadata | `ownership/` and `engine/gecko/profiles` |
| Theme | Tokens and assets applied to Solance chrome CSS | `customisation/theme-engine`; no Gecko internals required |
| Extension | Gecko WebExtension plus optional Solance API permissions | `extensions/`; runtime hosted by Gecko |
| Local privacy event | Solance event generated from policy decisions and Gecko signals | `privacy/privacy-dashboard`; local storage only |

## 7. Known limitations and non-promises

- Gecko API changes can break the overlay on every upstream rebase. A rebase
  and integration-test budget is required.
- Some Gecko/Firefox services assume Firefox infrastructure. Removing or
  replacing them must be verified at build and runtime; a disabled preference
  is not proof that no network request can occur.
- Fingerprinting cannot be eliminated. Standard protections can be bypassed and
  strict modes can break sites.
- Private browsing does not hide traffic from the network, employer, operating
  system or a compromised device.
- DNS-over-HTTPS moves trust to the selected resolver; it does not make the
  resolver trustworthy.
- Secure deletion is not guaranteed on all storage media, file systems, backups
  or snapshots.
- The exact pinned revision, supported Gecko modes and patch set are open
  decisions. See [`../development/unresolved-decisions.md`](../development/unresolved-decisions.md).

## 8. Research basis

These sources were checked while writing this design note. They do not replace
verification against the pinned Gecko revision.

- MozillaWiki, "Mobile/GeckoView": GeckoView is an Android library for
  embedding Gecko and powers Firefox for Android and other Mozilla Android apps.
  <https://wiki.mozilla.org/Mobile/GeckoView>
- `mozilla/qbrt` issue #182, comment on porting to WebView (2021): Gecko has no
  desktop embedding API equivalent to the WebKit API; building an application
  that embeds Gecko on desktop looks like forking Firefox into a different app.
  <https://github.com/mozilla/qbrt/issues/182>
- Chris Lord, "State of Embedding in Gecko" (2016): GeckoView was the only
  maintained embedding solution and was Android-only; there were no first-class
  desktop embedding solutions.
  <https://www.chrislord.net/2016/03/08/state-of-embedding-in-gecko/>
- Firefox Source Docs, "WebExtensions API Implementation Basics" and "Background":
  WebExtension APIs are defined by JSON schemas and implemented as `ExtensionAPI`
  classes; API implementations run with chrome privileges and use XPCOM or
  ChromeOnly WebIDL.
  <https://firefox-source-docs.mozilla.org/toolkit/components/extensions/webextensions/basics.html>
  <https://firefox-source-docs.mozilla.org/toolkit/components/extensions/webextensions/background.html>
- Firefox Source Docs, "Gecko": XPCOM, XPIDL, DOM and WebIDL are internal Gecko
  mechanisms that allow components to be implemented in C++, JavaScript or Rust.
  <https://firefox-source-docs.mozilla.org/overview/gecko.html>
