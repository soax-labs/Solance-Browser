# Unresolved Technical Decisions and Gecko Limitations

**Status:** living document. Resolve decisions with ADRs; update this file when a
decision is made. IDs are referenced from other documents.

## A. Gecko and platform decisions

| ID | Decision needed | Why it matters | Earliest milestone |
| --- | --- | --- | --- |
| D-001 | Pinned Gecko revision, update cadence and rebase owner | Every adapter and patch is version-locked; security updates require a workable rebase | M1 |
| D-002 | Exact overlay mechanism: in-tree component layout, patch application, product build entry point | Determines repository-to-overlay workflow and build reproducibility | M1 |
| D-003 | Browser chrome strategy: how Solance replaces Firefox chrome and how much upstream chrome code is reused or removed | High coupling and highest UI change rate; must preserve sandbox and privileged-page isolation | M1 |
| D-004 | Supported desktop platforms and minimum OS versions; whether Android is in scope | Affects platform adapters, packaging, tests and sandbox assumptions | M1 |
| D-005 | Confirmed list of Gecko interfaces, preferences and hooks for each privacy capability | Current names are representative, not verified against a pinned tree | M1 |
| D-006 | Exact mechanism for tracker, cookie, storage, referrer and permission enforcement beyond preferences | Preferences alone may not express per-site policy, custom presets or local decision records | M1–M3 |
| D-007 | Update client behaviour, default update-check policy and endpoint model | Update checks are network activity; security requires updates but privacy forbids hidden traffic | M1, M8 |
| D-008 | Certificate revocation checking (for example OCSP/CRLite) behaviour and resulting network traffic | TLS may contact CAs or use remote data; must be documented in the network inventory | M1 |
| D-009 | How to guarantee telemetry and crash submission are absent/off at build time, not only by preference | A disabled preference does not prove no code path can send data | M1, M8 |
| D-010 | Gecko WebExtensions API set at the pinned revision and supported manifest versions | Defines extension compatibility and custom API gaps | M1, M6 |

## B. Product, legal and process decisions

| ID | Decision needed | Why it matters | Earliest milestone |
| --- | --- | --- | --- |
| D-011 | Final product name, trademark check and domains | "Solance" is a working name only; schema IDs use reserved `.example` hosts | Before public release |
| D-012 | Confirm MPL-2.0 license and contribution terms | ADR-0008 records an initial choice requiring owner confirmation | Before external contributions |
| D-013 | Private vulnerability-reporting channel and security contact | `SECURITY.md` cannot name a monitored channel yet | Before public release |
| D-014 | Code of Conduct enforcement contact | Required for fair enforcement | Before public community spaces |
| D-015 | CI hosting, overlay build runners and secret management | Gecko builds need significant runners and protected signing secrets | M1 |
| D-016 | Release signing keys, package identities/certificates and distribution channels | Supply-chain security and OS trust | M8 |
| D-017 | Default search setup: first-run user choice versus another no-default flow | No remote provider may be preselected | M2–M3, M7 |
| D-018 | Third-party asset and list licenses: fonts, icons, tracker lists | Tracker lists and assets have separate licenses and attribution requirements | M3, M5 |

## C. Data, configuration and ownership decisions

| ID | Decision needed | Why it matters | Earliest milestone |
| --- | --- | --- | --- |
| D-019 | OS paths for global, profile, cache and runtime roots; custom-root restrictions | Needed for portability, locking and deletion correctness | M2 |
| D-020 | Full profile export container, extension and integrity format | `formats.md` defines classes but not the container | M4 |
| D-021 | Firefox and other-browser import compatibility and tested versions | Gecko format similarity is not sufficient proof of safe import | M4 |
| D-022 | Encryption-at-rest backend (OS keychain versus NSS/Gecko crypto) and recovery model | Wrong choice risks data loss or false security | M4 |
| D-023 | Sync protocol, end-to-end encryption, metadata protection and conflict resolution | Required before any sync implementation; derives from ADR-0004 | M7 |
| D-024 | Protected export/import of passwords and keys | Must avoid plain-text secret export while staying useful and recoverable | M4 |
| D-025 | Secure-deletion wording and platform-specific limits | Laws and storage hardware vary; the UI must not overpromise | M4 |
| D-026 | Scope and format of backup snapshots and rollback retention | Affects disk use, privacy and restore correctness | M4 |
| D-027 | Whether workspace scope is needed before M5 and which keys it accepts | Workspace privacy boundaries must be explicit before UI exposes them | M2 |

## D. Extensions and customisation decisions

| ID | Decision needed | Why it matters | Earliest milestone |
| --- | --- | --- | --- |
| D-028 | Reserved Solance extension namespace and permission identifiers | Needed for API schemas, docs and permission tests | M6 |
| D-029 | Extension signing policy, local unsigned install rules and update source trust | Balance developer freedom with user safety | M6 |
| D-030 | Optional third-party distribution source model and user disclosure | Sources are off by default but need a concrete contract | M6 |
| D-031 | Whether a Firefox add-on compatibility mode is offered | Affects user expectations and test scope | M6 |
| D-032 | Interaction between extension capabilities and privacy presets | An extension must not silently weaken a privacy setting | M6 |
| D-033 | User-script sandbox, permissions and default state | Executable user code is the highest-risk customisation path | M5 |
| D-034 | Layout, shortcut, gesture and full customisation package schemas | Only theme and configuration schemas exist today | M5 |
| D-035 | Shareable package archive format, size/asset limits and contrast thresholds | Needed for safe import/export and consistent themes | M5 |
| D-036 | Accessibility precedence details (forced colours, contrast, reduced motion, text scaling) | Themes and user overrides must not override required accessibility | M5 |
| D-037 | How themes and extensions share toolbar/UI extension points | Both may want to add or change UI items | M5–M6 |

## E. Privacy and security decisions

| ID | Decision needed | Why it matters | Earliest milestone |
| --- | --- | --- | --- |
| D-038 | Concrete fingerprinting mechanisms for `standard` and `strict`, with breakage tests | Current names are policy intent, not verified protection | M3 |
| D-039 | DNS-over-HTTPS behaviour: resolver discovery, fallback, leak tests and UI disclosure | Incorrect DoH can leak or reduce user control | M3 |
| D-040 | Safe-browsing opt-in provider model, or a local-only alternative | Security trade-off; default must stay off without disclosure | M3, M7 |
| D-041 | Tracker-list provenance, update procedure and remote opt-in flow | Bundled lists need a source, license and update owner | M3 |
| D-042 | Automated network-egress audit method for default builds | Required to support "no hidden remote activity" claims | M1, M3 |
| D-043 | Site-isolation expectations and tests for Solance windows | Gecko controls isolation; Solance must not weaken it and must verify it | M3 |
| D-044 | Secure-storage API and threat model for credentials, keys and tokens | Central to credential, backup and sync security | M2–M4 |
| D-045 | Permission prompt routing and revocation behaviour in Gecko | Product UX and immediate revocation need verified integration | M3 |
| D-046 | Logging and diagnostic redaction rules and retention | Logs can leak browsing data; retention must be defined | M2 |

## Gecko integration limitations (not decisions)

These are constraints, not choices:

1. **No supported desktop embedding API.** Gecko cannot be treated as a
   third-party rendering library. `libxul` has no stable ABI. GeckoView is
   Android-only. The product must be built inside a Gecko source tree.
2. **No stable internal ABI.** XPCOM, WebIDL, privileged JavaScript modules,
   preferences and chrome structure change between Gecko revisions.
3. **Browser chrome is coupled to Firefox.** Replacing or removing Firefox UI
   and startup flows requires upstream overlay work and ongoing rebase effort.
4. **Some Firefox features assume Firefox services.** Accounts, telemetry, crash
   reporting, updates, search, safe browsing and add-on services need explicit
   decoupling and verification.
5. **Preferences are not a complete policy engine.** Some privacy behaviour needs
   code changes in Gecko components; a preference name alone is not proof.
6. **Sandboxing is Gecko's.** Solance depends on Gecko's process model and must
   not relax it. Site-isolation changes are upstream security work.
7. **Fingerprinting resistance is partial.** Any product-level claim must be
   limited to tested mechanisms and known bypasses.
8. **Network behaviour cannot be eliminated.** Browsing, DNS, TLS and updates
   require network traffic. Privacy work is about disclosure, minimisation,
   user control and verification, not a zero-network claim.
9. **Upstream security releases require timely rebases.** A diverged patch set
   creates security debt; merge and test capacity is a hard requirement.
10. **WebExtensions are Gecko's runtime.** Solance can add reviewed APIs and
    policy, but cannot treat every Firefox extension or API as a stable
    contract without testing.

## Resolution process

When a decision is made:

1. Write an ADR under `docs/decisions/`.
2. Update this file to link the ADR and mark the item resolved.
3. Update affected module READMEs, defaults, schemas, tests and roadmap.
