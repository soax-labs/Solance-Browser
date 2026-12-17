# Testing Architecture

**Status:** architecture. The only implemented test helper is the scaffold
validator. No browser test suite exists yet.

## 1. Principles

1. Test at the lowest level that can prove the behaviour.
2. Every privacy, security, migration and data-format rule needs a regression
   test before release.
3. Tests use synthetic data only: no real browsing history, credentials,
   tracking identifiers or personal information.
4. Tests must not depend on the public internet. Remote-service tests use a
   local mock or an explicitly enabled integration environment.
5. A test that needs Gecko must state the pinned revision and skip clearly when
   no built overlay is available. It must not pretend to cover Gecko behaviour
   when it only tests a mock.
6. Untrusted-input tests must cover malformed, oversized, adversarial and
   version-skewed inputs.

## 2. Test levels and locations

| Level | Location | Scope |
| --- | --- | --- |
| Unit | `<module>/tests/unit/` (backend and frontend modules) | One module, pure logic, parsers, schema and policy decisions |
| Integration | `<module>/tests/integration/` or `tests/integration/` | Several modules through public interfaces, ports and fake adapters |
| Gecko integration | `tests/integration/` with the `gecko` label | Real adapters against a built overlay at the pinned revision |
| System | `tests/system/` | Launches the packaged browser in a controlled profile |
| End-to-end | `tests/end-to-end/` | User-level flows across UI, engine and storage |
| Regression | `tests/regression/` | Fixed bugs with stable identifiers |

Cross-cutting suites under `tests/`:

| Directory | Focus |
| --- | --- |
| `tests/unit/` | Shared test utilities and host-only unit tests without a module home |
| `tests/integration/` | Cross-subsystem and Gecko adapter integration |
| `tests/system/` | Process startup, profile locking, packaging smoke tests |
| `tests/end-to-end/` | Browser workflows |
| `tests/privacy/` | Tracker, cookie, storage, fingerprinting, DNS, referral and no-egress regression |
| `tests/security/` | Sandbox boundaries, permission checks, import fuzzing, signature failures |
| `tests/performance/` | Startup, memory, UI responsiveness and large-profile behaviour |
| `tests/compatibility/` | Web-platform and extension compatibility against the pinned Gecko |
| `tests/accessibility/` | Keyboard navigation, screen reader semantics, contrast, reduced motion |
| `tests/portability/` | Profile and package portability across platforms and schema versions |
| `tests/fixtures/` | Synthetic data fixtures with provenance notes |

A module directory may also own focused tests beside its code; see the build
system guide for the C++ and frontend layouts.

## 3. Required test areas

### Privacy regression tests

- Default values match `docs/privacy/defaults.md` and `data/defaults/`.
- Invalid privacy configuration falls back to stricter documented defaults.
- Site override applies only to its origin and respects policy locks.
- Standard and strict presets expand to the documented fields.
- Clearing one category never deletes unrelated categories.
- Private windows do not write persistent history, cookies or cache into the
  normal profile.
- Default builds make no unexpected outbound requests at startup or idle.
  This requires an overlay build and a controlled network harness.
- Profile import/export and deletion exclude private data.

### Security tests

- Permission denial and revocation for every custom extension API.
- Sandbox tests prove extension and content contexts have no chrome access.
- Malformed manifests, themes, backups, imports and configuration are rejected
  without partial application or path escape.
- Update signature failure blocks installation.
- Logs redact passwords, tokens and page content.
- Fuzz targets for configuration, theme, extension manifest and import parsers.

### Configuration migration tests

For every migration: valid input, partial input, unknown keys, wrong types,
future version refusal, idempotence, backup creation and rollback on failure.

### Data portability tests

Round-trip export/import per data class, cross-platform paths, large histories,
missing optional classes, corrupted manifests/checksums, selective export,
backup/restore, permanent deletion and documented format-version refusal.

### Extension permission tests

Install with each permission denied, granted, optional and revoked; permission
increase on update; unsupported API; unknown newer API version; source disabled;
and attempts to call custom APIs from content scripts where not allowed.

### Cross-platform and accessibility tests

- Same profile logic and data formats on Windows, Linux and macOS (and Android
  if in scope).
- Platform path and permission adapters.
- Keyboard-only operation of primary flows, focus order, labels, contrast and
  reduced motion.
- Performance budgets for startup, tab operations and large bookmark/history
  sets once numbers are defined.

## 4. Test doubles and fakes

- Domain tests use port fakes, for example a fake engine or fake clock.
- Fakes must not be shipped in the browser binary.
- Gecko integration adapters are tested against real Gecko. A fake Gecko can
  test adapter logic but cannot satisfy a Gecko integration requirement.
- Fixtures are small, generated or hand-written synthetic files. Record origin
  and license for any non-synthetic fixture.

## 5. CI gates (planned as code lands)

| Stage | Mandatory for merge | Notes |
| --- | --- | --- |
| Scaffold validation | Yes, now | Python validator and CMake configure/CTest |
| Formatting | When source exists | `.clang-format`; other languages when chosen |
| Compilation | When host/overlay targets exist | Supported platforms |
| Static analysis | When C++ exists | Warnings, `.clang-tidy` |
| Unit tests | Always for changed logic | Fast, offline |
| Integration tests | Yes | Offline with fakes; Gecko tests on overlay runners |
| Privacy and security regression | Yes | Blocks privacy/security changes |
| Dependency audit | Yes for dependency changes | Licenses, lockfiles, known vulnerabilities |
| Performance | Scheduled and release gate | Budgets defined before enforcing |
| Release verification | Release only | Signatures, checksums, package install smoke test |

CI configuration lives in `.github/workflows/` and `build/automation/`.
Release jobs must fail closed. A skipped required job is not a pass.

## 6. Current state

- Implemented: `tools/validators/validate_scaffold.py` with JSON Schema checks.
- Planned: every browser test suite above.
- No test results for browser behaviour exist.
