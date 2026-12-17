# Contributing

Solance is currently in the **architecture layout phase**. The most useful
contributions now are architecture reviews, Gecko integration research, threat
model input, privacy defaults review and documentation fixes.

## Ground rules

1. Read [`docs/architecture/overview.md`](docs/architecture/overview.md) and the
   relevant module README before proposing a change.
2. Keep privacy, ownership and freedom requirements explicit. State which
   default changes and whether any new network access is introduced.
3. Do not invent Gecko APIs. Say whether a requirement uses an existing Mozilla
   interface, needs an upstream Firefox change, or is custom code. Record
   unverified interface names as open questions.
4. Do not add placeholder implementations that look complete. Mark unfinished
   work as planned. A stub must fail visibly or not be built.
5. Do not weaken a security control or privacy default without an ADR.
6. Keep modules small and dependencies explicit. Domain modules must not call
   Gecko directly; use or define a port implemented by `engine/gecko/`.
7. Update docs, schemas, defaults and tests together with behaviour changes.

## Design changes

Significant decisions use an Architecture Decision Record in
[`docs/decisions/`](docs/decisions/README.md). Copy the structure of an existing
ADR, use the next number, and set the status to `Proposed` until reviewed.

## Code and style

- C++20, two-space indentation, `.clang-format` and `.clang-tidy` at the root.
- TypeScript is preferred for new frontend code. JavaScript is allowed where a
  Gecko chrome API requires it.
- Python development tools use the standard library unless a documented
  validator dependency is required.
- Configuration is versioned JSON validated by a schema. Never add an
  unversioned format.
- Source files use the MPL-2.0 notice:

```text
This Source Code Form is subject to the terms of the Mozilla Public
License, v. 2.0. If a copy of the MPL was not distributed with this
file, You can obtain one at https://mozilla.org/MPL/2.0/.
```

## Tests

Add tests at the lowest useful level:

- module unit tests beside the module;
- cross-subsystem tests under `tests/`;
- privacy and security regression tests for every privacy or security change;
- Gecko integration tests only where a built overlay is available.

Test data must not contain real personal data, credentials, browsing history or
tracking identifiers. Use synthetic fixtures and document their origin.

## Commits and reports

Keep changes focused. Describe the user-visible effect, privacy impact, network
impact and tests run. Report anything you could not verify.

## Conduct and security

Follow [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md). Report vulnerabilities as
described in [`SECURITY.md`](SECURITY.md) and do not open public issues with
exploit details.
