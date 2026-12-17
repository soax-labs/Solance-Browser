# Security Architecture

**Status:** design baseline. No browser security control is implemented.

## 1. Security posture

Solance inherits Gecko's web-content sandbox, process isolation, site isolation,
TLS and cryptographic libraries. Product code sits around those mechanisms and
must never relax them for convenience. The highest-risk Solance surfaces are
configuration parsing, extension APIs, import/export, customisation packages,
permission UI and updates.

## 2. Subsystems

| Subsystem | Responsibility | Boundary |
| --- | --- | --- |
| `security/sandbox` | Document and test the product's use of Gecko sandbox levels; review any proposed change | Gecko owns the sandbox; Solance does not implement one |
| `security/process-isolation` | Verify product services respect process boundaries and do not expose privileged handles to content | Gecko process model |
| `security/certificate-validation` | Certificate error and override UI policy, revocation-check policy, no silent downgrade | Gecko/NSS |
| `security/secure-storage` | Key storage and encryption primitives for profile, backup and sync secrets | OS keychain or NSS/Gecko crypto; exact backend open |
| `security/credential-protection` | Password capture, autofill origin checks, reveal/copy policy and export protection | Services and ownership |
| `security/content-security` | CSP for privileged Solance pages, isolation from web content and safe rendering rules | Gecko chrome |
| `security/extension-security` | Permission review, API capability checks, package validation and revocation hooks | Extensions and Gecko WebExtensions |
| `security/update-verification` | Signature and integrity checks for updates and packages | Build, packaging and Gecko update client |
| `security/integrity` | Verify shipped resources, themes and critical data against tampering | Installer and runtime |
| `security/threat-management` | Maintain the threat model and abuse cases; drive reviews | All subsystems |
| `security/security-auditing` | Security-relevant local logs, review checklists and audit tooling | Diagnostics, local-only by default |
| `security/vulnerability-management` | Triage, tracking and disclosure coordination | Maintainers and upstream Mozilla process |

## 3. Core controls

### Least privilege

Every process, extension and API gets only the capabilities it needs. Custom
extension APIs check permissions on every call, not only at install time.
Privileged pages are not web-accessible. Content processes never receive raw
profile paths, keys or XPCOM objects.

### Untrusted data handling

Configuration, themes, extensions, imports, backups and update metadata are
untrusted input. Validate schema, version, size, path containment, symlinks and
encoding. Reject executable content in declarative packages. Parse errors must
not echo secrets or raw page content into logs.

### Secure storage

Secrets use the `security/secure-storage` boundary. The implementation will use
a reviewed OS keychain or NSS/Gecko facility. No custom cipher, hand-written key
derivation or secret-in-JSON storage is allowed. The backend and recovery model
are open decisions.

### Content and UI isolation

Privileged interface pages run in the browser chrome context with a restrictive
content security policy. Web content is rendered in tabs through Gecko and is
never inserted into privileged DOM. Remote content is not allowed in
security-sensitive chrome without explicit review and sandboxing.

### Extensions

Extensions use Gecko's WebExtensions sandbox and declared permissions. Upstream
WebExtension APIs can expose powerful capabilities; the product must show
meaningful permission descriptions and define how extension capabilities
interact with privacy presets. Custom APIs are small, typed and audited.

### Updates and integrity

Release artifacts and updates must be signed and verified before installation.
Signature failure blocks the update. Reproducible builds are a goal, not a
current property. The signing keys, update endpoints and release process are
open decisions.

### Local security data

Security logs and audit records are local by default. They must not include
passwords, tokens, page content or full sensitive URLs. Exporting them is an
explicit user action.

## 4. Security review triggers

A review is required before merging changes to:

- anything in `engine/gecko/` that touches permissions, cookies, networking,
  process boundaries, updates or extension APIs;
- `security/`, `extensions/permissions`, `extensions/sandbox`,
  `sync/encryption` or `ownership/encryption`;
- custom theme, configuration or import parsers;
- installer, signing, update or release automation.

The review must check misuse cases, failure behaviour, data exposure, test
coverage and whether Gecko already provides a safer mechanism.

## 5. Dependency policy

- No new runtime dependency without a recorded reason, license and security
  review.
- Prefer Gecko, operating-system or standard-library facilities over new
  libraries.
- Pin and verify build dependencies. Keep an inventory of third-party code and
  its licenses.
- Development-only dependencies such as `jsonschema` for the validator are
  allowed and must remain outside the shipped browser.

## 6. Open security work

- Threat model validation with external reviewers.
- Private vulnerability-reporting channel.
- Secure-storage backend and key recovery.
- Sync end-to-end encryption design.
- Update signing, release verification and reproducible builds.
- Network-egress audit of the default build.
- Sandbox and process-boundary review for the Gecko overlay.
