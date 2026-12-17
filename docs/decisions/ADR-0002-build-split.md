# ADR-0002: Split CMake Host Builds from the Mozilla `mach` Product Build

- Status: Accepted for planning
- Date: 2026-12-16

## Context

The project uses C++20, Rust and frontend languages. Mozilla's build system
already builds Gecko, SpiderMonkey, Rust dependencies and platform packaging.
Replacing that system with CMake for engine-integrated code would duplicate a
large, security-critical build and is not supported by Mozilla.

Independent host tools still need a simple build and test path.

## Decision

Use two build planes:

1. **Mozilla build plane:** the integrated browser, engine adapters, browser
   chrome, Gecko patches and extension API implementations are built with
   Mozilla's `mach` build system inside the pinned overlay.
2. **CMake plane:** Gecko-independent host libraries, command-line tools,
   validators and future standalone test helpers are built with CMake 3.28+ and
   C++20.

CMake must never define a target that links Gecko. `SOLANCE_ENABLE_GECKO=ON`
only checks that a candidate overlay path exists. The layout phase defines no
compiled browser targets.

Frontend code is bundled by the build system that owns its host: the Mozilla
build for privileged chrome assets, and a dedicated frontend build only if a
standalone component needs it.

## Alternatives considered

- **CMake builds everything:** not feasible for Gecko without duplicating and
  maintaining Mozilla build logic.
- **Mozilla build system builds everything, including tools:** possible, but
  slow and awkward for small validators and host utilities.
- **Bazel or Meson for host tools:** adds a second new build language without a
  clear benefit.

## Consequences

- Contributors need both CMake and Mozilla build prerequisites, depending on
  the component.
- Shared C++ code must use a boundary that both build systems can compile.
  ABI-safe C interfaces between standalone host tools and the overlay are
  preferred; direct C++ ABI sharing is avoided.
- CI needs separate jobs for CMake validation and overlay builds.
- Module `CMakeLists.txt` files are added only when real C++ targets exist.

## Follow-up

Document exact `mach` commands, pinned toolchain versions and overlay build
entry points in `build/` when M1 starts.
