# Security Model

**Status:** design baseline. This is not a complete threat model or a security
claim for unimplemented code.

## 1. Assets

- User data: history, bookmarks, passwords, downloads, sessions, tabs,
  workspaces, configuration and profile files.
- Secrets: password-store keys, sync keys, encryption keys, tokens.
- Integrity of the browser binary, resources, extensions, themes, updates and
  configuration.
- User privacy: network metadata, browsing patterns, fingerprinting surface and
  the existence of private sessions.
- Gecko's process and sandbox boundaries.

## 2. Trust boundaries

| Boundary | Trusted side | Untrusted side | Main controls |
| --- | --- | --- | --- |
| Web content vs browser | Parent, chrome and engine | Content processes and web pages | Gecko process isolation, sandbox and site isolation; Solance does not weaken them |
| Extension vs browser | Gecko extension framework and reviewed API code | Extension code, content scripts and extension pages | WebExtensions sandbox, manifest permissions, user consent, custom API checks |
| Solance UI vs engine | Privileged chrome and domain facades | Web content embedded in tabs | No direct content access to chrome APIs; privileged pages are not web-accessible |
| Profile vs external input | Active profile | Imported files, themes, backups, extensions | Schema validation, size limits, path containment, signature checks where available |
| Solance vs remote services | Local browser | Search, sync, DNS, update, list and reputation providers | Disabled by default unless disclosed; explicit configuration; minimal data |
| Browser vs operating system | User account and OS security | Other local users, malware, forensic access | OS permissions, OS keychain, optional profile encryption; limits documented |
| Build vs release artifact | Reviewed source | Tampered binary, package or update | Reproducible-build goal, signing, update verification, integrity checks |

## 3. Attacker classes considered

- Malicious website or tracker trying to escape the sandbox, fingerprint the
  user or access another site's data.
- Malicious or compromised extension with granted permissions.
- Malicious theme, configuration, import file, backup or extension package.
- Network attacker or untrusted DNS/DoH provider.
- Local unprivileged process or another user on the same device.
- Compromised update channel or signing key.
- Accidental data disclosure through logs, exports, diagnostics or crash dumps.

Out of scope for the browser alone: a compromised operating system, kernel or
firmware; a compromised device with unlocked access; physical coercion; and
guaranteed anonymity against a global network observer.

## 4. Security rules

1. **Reuse Gecko security.** Solance does not implement its own TLS, web
   sandbox, parser, renderer or JavaScript engine.
2. **Least privilege.** Process, extension and component permissions are
   explicit and revocable.
3. **Data minimisation.** Collect only what a feature needs. Logs never include
   secrets, page content or full URLs by default.
4. **Untrusted input.** Treat all imported, downloaded and extension-supplied
   data as hostile. Validate schemas, lengths, paths and signatures.
5. **No security downgrade for convenience.** Missing policy or validation data
   must not disable a protection.
6. **Crypto through reviewed primitives.** Use operating-system or NSS/Gecko
   cryptographic facilities. Do not invent a cipher or key-storage format.
7. **Update integrity.** Updates must be signed and verified before install.
   Verification failure blocks the update and shows a diagnostic.
8. **Local diagnostics are data.** Privacy dashboards, logs and crash data stay
   local and are exported only by explicit user action.
9. **Security review triggers.** Changes to sandboxing, permission checks,
   extension APIs, update code, cryptography, profile deletion or import
   parsing require security review and regression tests.

## 5. Non-promises

- No browser can stop every fingerprinting technique or tracking method.
- Safe browsing is off by default in this design; users who need reputation
  checks must opt in when that feature exists.
- DNS-over-HTTPS shifts trust to the resolver; it is not a trust guarantee.
- Encryption at rest does not protect data while the profile is unlocked or the
  device is compromised.
- Secure deletion is best-effort on modern storage and cannot reach backups or
  snapshots it does not control.
- Themes and declarative customisations reduce attack surface, but all imported
  data still needs validation.

See also [`../security/architecture.md`](../security/architecture.md) and
[`../security/threat-model.md`](../security/threat-model.md).
