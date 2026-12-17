# Security Policy

## Project status

Solance is in the architecture layout phase. There is no browser binary and no
supported release. No security claims can be made for unimplemented features.

## Reporting a vulnerability

Do **not** open a public issue for a vulnerability or include exploit details,
personal data, credentials or browsing data in a public report.

A private reporting channel has not been established yet. This is tracked in
[`docs/development/unresolved-decisions.md`](docs/development/unresolved-decisions.md).
Until a private channel exists, contact the project maintainer through the
private channel used to access this repository. The maintainers must replace
this section with a monitored private reporting address before the first
public release.

Include the affected path or feature, the impact, steps to reproduce with
synthetic data, and any suggested fix. Do not test against systems or data you
do not own or have permission to test.

## Scope

In scope once code exists:

- Solance application code, configuration handling, migration and import/export.
- Theme, customisation and extension permission boundaries.
- Integration adapters in `engine/gecko/`.
- Profile, backup, restore, encryption and deletion behaviour.
- Packaging, update verification and release integrity.

Out of scope for this project alone:

- Unmodified upstream Gecko vulnerabilities. Report those to Mozilla following
  its security process, and notify this project if Solance is affected.
- Vulnerabilities in third-party sync providers, password managers, search
  providers or extensions that are not part of Solance code.

## Security design references

- [`docs/security/architecture.md`](docs/security/architecture.md)
- [`docs/architecture/gecko-integration.md`](docs/architecture/gecko-integration.md)
- [`docs/security/threat-model.md`](docs/security/threat-model.md)

## Disclosure

Coordinate disclosure with the maintainers. Do not publish details before a
fix or mitigation is available and users have had a reasonable time to update.
