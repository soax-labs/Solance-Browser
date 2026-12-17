# Security (`security/`)

Owns Solance-side security policy, reviews and primitives around Gecko's sandbox and cryptographic infrastructure.

## Responsibilities

Sandbox and process-isolation expectations, certificate validation policy, secure storage primitives, credential protection, privileged-page content security, extension security, update verification, integrity, threat management, local auditing and vulnerability coordination.

## Modules

| Module | Purpose |
| --- | --- |
| [`sandbox/`](sandbox/README.md) | Documents and tests Solance's use of Gecko sandbox levels. Solance does not implement a sandbox. |
| [`process-isolation/`](process-isolation/README.md) | Verifies product services respect Gecko process boundaries and expose no privileged handles to content. |
| [`certificate-validation/`](certificate-validation/README.md) | Certificate error and override policy, revocation-check policy and downgrade protection rules around Gecko/NSS. |
| [`secure-storage/`](secure-storage/README.md) | Key storage and encryption primitives for profile, backup, account and sync secrets. Backend is an open decision. |
| [`credential-protection/`](credential-protection/README.md) | Origin checks, capture, autofill, reveal, copy and export rules for saved credentials. |
| [`content-security/`](content-security/README.md) | CSP and isolation rules for privileged Solance pages and safe rendering of untrusted values. |
| [`extension-security/`](extension-security/README.md) | Security review rules, package checks and API capability verification for extensions. |
| [`update-verification/`](update-verification/README.md) | Signature and integrity verification requirements for updates and installable packages. |
| [`integrity/`](integrity/README.md) | Integrity checks for shipped resources, themes and critical data against tampering or corruption. |
| [`threat-management/`](threat-management/README.md) | Maintains the threat model, abuse cases and security review triggers. |
| [`security-auditing/`](security-auditing/README.md) | Local security audit records, checklists and review tooling. Never uploaded automatically. |
| [`vulnerability-management/`](vulnerability-management/README.md) | Tracks reports, coordinates fixes and disclosure, and works with upstream Mozilla on Gecko issues. |

## Boundaries and dependencies

Depends on `core` and reviewed platform or Gecko cryptographic facilities. Solance does not implement its own sandbox, TLS stack or cipher. Any control change needs a security review.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
