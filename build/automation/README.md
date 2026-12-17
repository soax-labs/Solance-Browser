# CI and Release Automation (`build/automation/`)

## Purpose

Holds automation definitions that are not the active GitHub workflow, and
documents which CI gates are real today and which are planned.

## Active workflow

The only active workflow is `.github/workflows/scaffold.yml`:

1. Runs `tools/validators/validate_scaffold.py` with its development-only
   `jsonschema` dependency.
2. Configures the CMake foundation with `SOLANCE_ENABLE_GECKO=OFF` and runs the
   scaffold test through CTest.

These jobs check the layout and data files. They do not compile or test a
browser.

## Planned gates

Enabled only when real targets exist; a placeholder job that always succeeds is
not allowed.

| Gate | Entry condition | Required check |
| --- | --- | --- |
| Compilation | First C++ host targets or overlay build | Build supported targets and platforms |
| Static analysis | C++ code exists | Compiler warnings and `.clang-tidy` |
| Formatting | Source files exist | `.clang-format` and chosen formatters |
| Unit tests | Module tests exist | Offline unit suites |
| Integration tests | Modules integrate | Offline integration and overlay tests with clear labels |
| Gecko integration tests | Overlay runner exists | Tests against the pinned Gecko revision |
| Privacy regression | Privacy code exists | Defaults, no-egress and policy tests |
| Security regression | Security-sensitive code exists | Permission, sandbox, import and signature tests |
| Dependency audit | Any dependency added | Licenses, pinned versions and vulnerability scan |
| Release verification | First release candidate | Signatures, checksums, manifests and install smoke test |

## Rules

- Secrets and signing keys never live in workflows, logs or the repository.
- A skipped or missing required job is not a pass.
- CI must fail closed on signature, integrity or permission-test failures.
- Build runners for Gecko need pinned toolchains; see `build/toolchains/`.

## Status

Scaffold. Only the layout validation and configure-only CMake jobs are defined.
