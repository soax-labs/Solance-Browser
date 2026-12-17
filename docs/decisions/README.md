# Architecture Decision Records

ADRs record significant design choices and their consequences. Status values:

- **Proposed:** open for review.
- **Accepted:** the baseline for implementation.
- **Accepted for planning:** chosen for the architecture, but a later proof of
  concept must confirm it before implementation.
- **Superseded:** replaced by a later ADR; keep the record.

| ADR | Decision | Status |
| --- | --- | --- |
| [ADR-0001](ADR-0001-gecko-overlay.md) | Use a pinned Gecko source overlay, not standalone embedding | Accepted for planning |
| [ADR-0002](ADR-0002-build-split.md) | Split CMake host builds from the Mozilla `mach` integrated build | Accepted for planning |
| [ADR-0003](ADR-0003-configuration-format.md) | Use versioned JSON configuration with layered precedence | Accepted |
| [ADR-0004](ADR-0004-local-first-sync.md) | Local-first profiles with optional, replaceable sync | Accepted |
| [ADR-0005](ADR-0005-extension-architecture.md) | Gecko WebExtensions plus a separate permissioned Solance API | Accepted for planning |
| [ADR-0006](ADR-0006-privacy-defaults.md) | Privacy-safe defaults and no hidden network activity | Accepted |
| [ADR-0007](ADR-0007-customisation-packages.md) | Declarative customisation packages without rebuilds | Accepted |
| [ADR-0008](ADR-0008-license.md) | Use MPL-2.0 for the repository | Accepted, owner confirmation pending |

## Template

```md
# ADR-NNNN: Title

- Status: Proposed | Accepted | Accepted for planning | Superseded by ADR-NNNN
- Date: YYYY-MM-DD

## Context

What problem or force requires a decision?

## Decision

What is chosen?

## Alternatives considered

What else was considered and why was it rejected?

## Consequences

What becomes easier, harder, required or forbidden?

## Follow-up

Open questions, proofs of concept or documents to update.
```
