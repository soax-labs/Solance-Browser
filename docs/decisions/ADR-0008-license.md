# ADR-0008: Use MPL-2.0 for the Repository

- Status: Accepted for the initial repository; project-owner confirmation pending
- Date: 2026-12-16

## Context

The browser integrates with Gecko, which is primarily licensed under the Mozilla
Public License 2.0 (MPL-2.0). The project needs a license file and a clear
contribution rule. File-level weak copyleft keeps modified MPL files open while
allowing combination with other code under compatible terms. The license choice
has not been explicitly confirmed by the project owner.

## Decision

License the repository under MPL-2.0. Include the full license text in
`LICENSE` and use the standard MPL notice in source files.

This ADR records the initial choice; the project owner must confirm it before
any public release or external contribution is accepted under these terms.

## Alternatives considered

- **GPL-3.0-or-later:** strong copyleft; can complicate some distribution and
  integration arrangements.
- **Apache-2.0/MIT:** permissive; allows proprietary forks without sharing
  improvements to Solance code.
- **No license:** default copyright forbids reuse and distribution.

## Consequences

- Modified MPL-covered files must remain under MPL-2.0.
- Third-party assets, fonts, icons, lists and extensions need license review
  before inclusion.
- Gecko patches remain under their upstream licenses; new Solance files use
  MPL-2.0.
- Contributions require a license-compatible copyright declaration; the exact
  contribution process is unresolved.
