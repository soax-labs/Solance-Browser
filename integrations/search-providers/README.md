# Search Providers

**Module:** `integrations/search-providers/`

## Purpose

Search provider descriptor format, privacy fields and opt-in rules. No provider is bundled as a remote default.

## Responsibilities

Own the capability described above. Expose explicit interfaces, keep internals private, document defaults and failure behaviour, and add tests appropriate to the module's risk when it is implemented.

## Dependencies

`services/search`, `data/schemas` descriptors

## Status

Scaffold only in the layout phase. The README and directory exist; no implementation exists unless the root README reports an implemented tool. See `docs/development/roadmap.md` for the delivery phase.
