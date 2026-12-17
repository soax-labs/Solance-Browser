# Cross-Subsystem Tests (`tests/`)

## Purpose

Holds test suites that span modules, platforms or privacy and security
guarantees. Module-focused tests live beside their modules when those modules
gain real code. The full strategy is in
[`docs/development/testing-architecture.md`](../docs/development/testing-architecture.md).

## Suites

| Directory | Focus | Status |
| --- | --- | --- |
| `unit/` | Shared unit utilities and host-only tests | Planned |
| `integration/` | Cross-subsystem and Gecko adapter tests | Planned |
| `system/` | Packaged-browser startup, process and profile tests | Planned |
| `end-to-end/` | User-level workflows | Planned |
| `privacy/` | Defaults, presets, sites, clear-data, private windows, no-egress | Planned |
| `security/` | Sandbox, permission, import and signature tests | Planned |
| `performance/` | Startup, memory, responsiveness and large profiles | Planned |
| `compatibility/` | Web-platform and extension compatibility | Planned |
| `accessibility/` | Keyboard, screen-reader, contrast and reduced motion | Planned |
| `portability/` | Data formats and cross-platform portability | Planned |
| `regression/` | Reproductions for fixed bugs | Planned |
| `fixtures/` | Synthetic test data with provenance notes | Planned |

## Rules

- Use synthetic data only. Never commit real browsing history, credentials,
  tokens or tracking identifiers.
- Tests run offline unless a suite explicitly documents an opt-in integration
  environment.
- A test using fakes must not claim Gecko integration coverage. Gecko tests use
  the real pinned overlay and carry a `gecko` label.
- The only implemented check now is the scaffold validator under
  `tools/validators/`, registered in CI and CTest.

## Dependencies

Test suites depend on public module interfaces, the overlay test harness for
Gecko tests, and the platform modules for cross-platform runs.

## Status

Scaffold only. No browser test files exist yet.
