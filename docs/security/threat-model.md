# Threat Model

**Status:** initial working model. It has not been validated by an external
review and does not cover unimplemented code.

## 1. Assets and security goals

| Asset | Goal |
| --- | --- |
| Browsing data and personal files | Confidentiality, integrity, user-controlled deletion |
| Saved passwords, keys and sync secrets | Confidentiality and integrity; never exposed to content or extensions without permission |
| Browser binary, resources, configuration and updates | Authenticity and integrity |
| Process and sandbox boundaries | No escape from content or extension sandboxes caused by Solance code |
| User network metadata (IP, DNS, destinations) | Minimise unintended disclosure; never promise anonymity |
| User choice and consent | No silent activation of telemetry, remote services or permission grants |

## 2. Actors

| Actor | Capability | Examples |
| --- | --- | --- |
| Web attacker | Controls a website, ads or subresources; can attempt browser or fingerprinting attacks | Tracker scripts, malicious page, DNS rebinding |
| Malicious extension author | Controls extension code, background page and content scripts | Over-broad host permissions, permission escalation |
| Malicious package author | Crafts theme, config, backup, import or update files | Path traversal, zip bomb, executable payload, schema abuse |
| Network attacker | Observes or modifies traffic; controls a resolver or proxy | TLS stripping, DNS spoofing, malicious DoH resolver |
| Local attacker | Runs unprivileged code, accesses profile files or the same account | Malware, another local user, forensic tool |
| Supply-chain attacker | Compromises a dependency, build system or signing key | Tampered update, malicious build dependency |
| Accidental disclosure | User or product exposes data by mistake | Logs with URLs, exports in a shared folder, crash dumps |

## 3. Abuse cases and planned mitigations

| Abuse case | Mitigation (planned unless noted) |
| --- | --- |
| Content reads profile files or keys | Gecko content sandbox; no privileged handles in content; no product code in content processes |
| Extension calls privileged API without grant | Permission check on every custom API call; Gecko WebExtensions sandbox; revoke reloads/disables extension |
| Theme or package writes outside its directory | Path containment validation; declarative assets only; reject symlinks/traversal |
| Imported file corrupts profile | Stage, validate, preview, limit sizes and keep rollback snapshot |
| Config typo silently weakens privacy | Unknown keys rejected; privacy-critical fallback is stricter; layered load reports errors |
| Telemetry or crash data leaves device silently | Defaults off; build/runtime network audit; explicit per-report consent |
| Remote service contacted after a failure | No automatic remote fallback; local-only error handling |
| Malicious update installed | Signature and integrity verification; verification failure blocks install |
| Password exposed in export or logs | Secrets excluded from config; protected export design; log redaction tests |
| DNS leak despite DoH choice | Document limit; test against pinned Gecko; do not promise zero leaks |
| Fingerprinting across sites | Standard/strict controls and partitioning; explicit non-promise of completeness |
| Private data persists after closing private window | Gecko private-session semantics plus tests; disclose OS/swap/network limits |
| Deleted profile remains in backups/sync/SSD | Explain deletion levels and limits; do not claim secure erase when unavailable |

## 4. Assumptions

- The operating system isolates user accounts and protects its keychain
  according to its own security model.
- Gecko's unmodified sandbox and TLS implementation are trusted.
- Users install Solance from a trusted source, and the release signing process
  is not compromised.
- The device is not already under full control of an attacker while the profile
  is unlocked.

If these assumptions fail, browser-level controls may not hold.

## 5. Out of scope

- Nation-state endpoint compromise or hardware implants.
- Coercion, camera/microphone surveillance outside browser permission, or
  shoulder surfing.
- Anonymity against a global passive network observer.
- Security of third-party providers beyond the contract Solance defines.
- Vulnerabilities in unmodified upstream Gecko, handled by Mozilla.

## 6. Review triggers

Update this model when adding a new process boundary, remote service, extension
API, sync provider, encryption mechanism, update path, import parser or any
feature that stores new personal data. Record open issues in
[`../development/unresolved-decisions.md`](../development/unresolved-decisions.md).
