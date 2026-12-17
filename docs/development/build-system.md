# Build System

**Status:** layout foundation. The root CMake project configures no browser
target. Configure-only CMake and the scaffold CTest pass in the layout phase with
no C++ compiler present. No C++ host target and no Gecko overlay build have been
compiled. The CI workflow includes a configure-only job for the foundation.

## 1. Two build planes

| Plane | Tool | Builds | Does not build |
| --- | --- | --- | --- |
| Host plane | CMake 3.28+, C++20 | Gecko-independent tools, libraries, validators and test helpers | The browser, Gecko adapters, `libxul`, chrome bundles |
| Product plane | Mozilla `mach` inside a pinned Gecko source overlay | Integrated browser, Gecko adapters, browser chrome, extension API implementations, platform packages | Independent host tools |

The split is recorded in [ADR-0002](../decisions/ADR-0002-build-split.md). CMake
must never define a target that links Gecko. Mozilla does not provide a stable
desktop embedding library.

## 2. Current CMake foundation

```text
CMakeLists.txt
build/cmake/
├── SolanceOptions.cmake   options, C++20 defaults
├── SolanceGecko.cmake     validates an external Gecko overlay path only
└── SolanceTests.cmake     registers the Python scaffold validator with CTest
```

Root options and discovery:

- The project starts with `LANGUAGES NONE`. `check_language(CXX)` finds a C++20
  compiler and enables CXX when one exists. If no compiler is found, layout-only
  configuration still succeeds with a warning because no compiled targets
  exist. Any real C++ host target requires a compiler.
- `SOLANCE_ENABLE_GECKO=OFF`: no Gecko checks. This is the default.
- `SOLANCE_ENABLE_GECKO=ON`: requires `SOLANCE_GECKO_SRC` to point to an
  external checkout containing `mach`, `browser/`, `toolkit/` and `js/src/`.
  This only checks paths. It does not compile Gecko or create a target.
- `BUILD_TESTING=ON`: registers `solance.scaffold_validation` if Python 3.10+
  is available.

Intended commands from the `browser/` directory:

```sh
cmake -S . -B out/build/default -DSOLANCE_ENABLE_GECKO=OFF
ctest --test-dir out/build/default --output-on-failure
```

`out/` is ignored. Never use `build/` as the binary directory because `build/`
contains source-level build tooling.

The Python validator can be run directly:

```sh
python -m pip install -r tools/validators/requirements.txt
python tools/validators/validate_scaffold.py
```

## 3. Adding C++ modules

Do not add CMake targets for empty modules. When a module gets real code, use
the structure below, adjusted to the module's needs:

```text
module-name/
├── CMakeLists.txt
├── include/
│   └── browser/
│       └── module_name/
│           ├── module.hpp
│           └── interfaces.hpp
├── src/
│   ├── module.cpp
│   └── implementation.cpp
├── tests/
│   ├── unit/
│   └── integration/
└── README.md
```

Rules:

- C++ modules use C++20, no compiler extensions and the include prefix
  `browser/<module_name>/`.
- Public headers expose abstract interfaces and value types, not Gecko types,
  platform handles or third-party library types.
- Engine-independent libraries can be built by CMake and tested standalone.
- Code that needs Gecko lives in `engine/gecko/` and is compiled inside the
  overlay by `mach`, not by CMake.
- A module's `CMakeLists.txt` defines one primary target and its tests, with
  explicit dependencies. No global include directories.
- Shared C++ ABI across the CMake/mach boundary is avoided. Use versioned C
  interfaces or data formats at that boundary.

## 4. Frontend modules

Frontend modules under `interface/` and frontend-heavy services use:

```text
module-name/
├── components/
├── pages/
├── styles/
├── state/
├── hooks/
├── services/
├── types/
├── tests/
└── index.ts
```

Not every module needs every directory; create only what has content. Rules:

- New frontend code is TypeScript, except where a Gecko chrome API requires
  JavaScript.
- Components consume design-system tokens and do not call Gecko internals.
- Privileged chrome and web-content pages are separate bundles with separate
  security rules.
- The bundle toolchain is not chosen yet. It must be pinned and audited before
  frontend code lands.

## 5. Configuration modules

Modules that own configuration data use:

```text
module-name/
├── schemas/
├── defaults/
├── validators/
├── migrations/
└── README.md
```

Shared canonical schema and default files currently live under `data/` so the
validator, tools and future modules use one copy. Modules reference those files
through typed loaders; they must not duplicate defaults.

## 6. Gecko overlay build

The exact `mach` entry point, overlay mechanism, pinned revision and toolchain
are open decisions for M1. The expected shape is:

1. Apply or link the Solance overlay into a pinned Gecko source checkout
   outside this repository.
2. Add Solance components using Mozilla build manifests in the overlay.
3. Build with the Mozilla bootstrap/`mach` flow for the target platform.
4. Run Solance-branded build and integration tests.
5. Produce packages that `packaging/` signs and publishes.

No commands are documented as working until M1 proves them.

## 7. Continuous integration

The active workflow in `.github/workflows/scaffold.yml` currently:

- runs the Python scaffold validator;
- configures the CMake project with Gecko disabled and runs CTest.

Planned jobs, to be enabled only when real targets exist:

| Job | Gate |
| --- | --- |
| Compilation | Host CMake targets and overlay build on supported platforms |
| Static analysis | `.clang-tidy`, compiler warnings, TypeScript and Python checks |
| Formatting | `.clang-format` check plus formatter checks for other languages |
| Unit tests | Per-module unit suites |
| Integration tests | Cross-module suites and overlay tests where available |
| Dependency audit | Lockfiles, license inventory and vulnerability scan |
| Release verification | Signatures, checksums, update manifest and install smoke test |

CI must not report a job as passing when the underlying target does not exist.
A job that has no real target stays absent and is listed as planned.

## 8. Toolchains and packaging

- `build/toolchains/` will pin compiler and SDK requirements per platform.
- `build/scripts/`, `build/packaging/`, `build/installers/`, `build/signing/`
  and `build/automation/` hold build-time automation only.
- `packaging/` holds platform package definitions, distribution metadata,
  update manifests and release notes.
- Signing keys never live in the repository or CI logs.

## 9. Dependencies

- Python validator dependency: `jsonschema` (development only), pinned by range
  in `tools/validators/requirements.txt`.
- C++ dependencies: none yet. Gecko dependencies come from the pinned overlay.
- Frontend dependencies: none yet. Adding one requires a reason, license and
  security check.
