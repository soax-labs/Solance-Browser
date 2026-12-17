# CMake Helpers (`build/cmake/`)

## Purpose

Provides the configure-only CMake foundation for Gecko-independent host code.
CMake does not build Gecko, browser chrome or `libxul`. The integrated browser is
built inside a pinned Gecko source overlay with Mozilla `mach` once that overlay
exists.

## Files

| File | Purpose |
| --- | --- |
| `SolanceOptions.cmake` | Declares `SOLANCE_ENABLE_GECKO`, `SOLANCE_GECKO_SRC` and C++20 defaults |
| `SolanceGecko.cmake` | Validates that a candidate Gecko overlay path has expected directories; creates no Gecko target |
| `SolanceTests.cmake` | Finds Python 3.10+ and registers the scaffold validator as a CTest test |

## Options

- `project(... LANGUAGES NONE)` plus `check_language(CXX)`: CXX is enabled when a
  compiler is found. A layout-only configure still succeeds with a warning on a
  machine without a C++ compiler; real host targets require one.
- `SOLANCE_ENABLE_GECKO` (default `OFF`): when `ON`, only checks
  `SOLANCE_GECKO_SRC` for `mach`, `browser/`, `toolkit/` and `js/src/`.
- `SOLANCE_GECKO_SRC` (default empty): path to an external, pinned
  `mozilla-unified`/`mozilla-central` checkout. Gecko is not vendored.
- `BUILD_TESTING` (from CTest, default `ON`): registers
  `solance.scaffold_validation` if Python is found.

## Intended commands

From `browser/`:

```sh
cmake -S . -B out/build/default -DSOLANCE_ENABLE_GECKO=OFF
ctest --test-dir out/build/default --output-on-failure
```

`out/` is ignored; do not use `build/` as the binary directory because it holds
source-level build infrastructure.

## Boundaries

- No imported Gecko target, include path or link dependency.
- Module `CMakeLists.txt` files are added only when real host targets exist.
- The overlay, pinned revision and `mach` entry point are open decisions for M1.
- These files are part of the CMake foundation and CI workflow. Configure and
  CTest passed with CMake 3.31.6 and Ninja on Windows with no C++ compiler
  present. Compiler-enabled and overlay builds remain unverified.

## Status

Scaffold. The root CMake project defines no browser or library target.
