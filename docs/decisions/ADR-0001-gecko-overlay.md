# ADR-0001: Gecko Source Overlay Instead of Standalone Embedding

- Status: Accepted for planning; proof of concept required in M1
- Date: 2026-12-16

## Context

Solance must use Gecko as its browser engine. Mozilla does not provide a
supported desktop embedding API. GeckoView is Android-only, and older desktop
embedding products such as XULRunner and the Gecko SDK are discontinued. There
is no stable `libxul` ABI for a standalone application to link against.

The architecture must still separate application code from Gecko, keep clear
module ownership and allow incremental development.

## Decision

Use a pinned Gecko source tree outside this repository and integrate Solance as
an overlay:

- product build and application identity are configured inside the pinned tree;
- Solance engine integration code is added as in-tree components;
- missing extension points use a small, documented and tested patch series;
- the integrated browser is built with Mozilla's `mach` build system;
- CMake builds Gecko-independent host tools, libraries and validators only;
- only `engine/gecko/` code uses Gecko interfaces, with domain modules using
  ports and facade contracts.

The exact Gecko revision, overlay mechanism and patch format remain open.

## Alternatives considered

- **Standalone C++ host linking `libxul`:** no stable ABI, no supported API,
  breaks on updates.
- **GeckoView:** Android only, not a desktop shell.
- **Gecko SDK/XULRunner:** discontinued and unmaintained.
- **Fork without an upstream sync process:** unacceptable security and
  maintenance risk.
- **Different engine:** violates the project requirement.

## Consequences

- A Gecko build environment, a rebase process and substantial integration tests
  are mandatory costs.
- Firefox chrome and privileged internals will change between upstream
  revisions; adapters must be version-locked.
- Solance cannot be shipped as a small C++ executable that downloads a binary
  Gecko SDK.
- Clean module boundaries inside the overlay remain possible through C++
  interfaces, WebIDL and WebExtension API boundaries.

## Follow-up

M1 must prove that a pinned Gecko tree can be built with a Solance shell, that
product code can call core model code, and that privacy hooks can be inserted
without relaxing sandboxing. Record the pinned revision and patch workflow in a
new ADR.
