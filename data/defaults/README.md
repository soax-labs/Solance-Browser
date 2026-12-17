# Defaults (`data/defaults/`)

## Purpose

Contains the shipped safe defaults used to start a new profile and to recover
privacy-critical settings when a layer is invalid. Defaults are versioned data,
not hidden code defaults.

## Files

| File | Purpose |
| --- | --- |
| `configuration.json` | Complete schema-version-1 configuration defaults |
| `privacy-presets.json` | Shipped `standard` and `strict` preset definitions |

## Invariants checked by the scaffold validator

- Both files validate against their schemas.
- `configuration.json` uses `privacy.preset = "standard"` and all preset-controlled
  fields match `privacy-presets.json`'s `standard` preset.
- Remote telemetry, crash submission, safe browsing, search suggestions, remote
  tracker-list updates, sync, automatic speculative connections, third-party
  extension sources and a default remote search provider are off or unset.
- DNS uses the system resolver and no resolver URL is preselected.
- Clearing on exit is off by default; profile encryption is off by default;
  local developer diagnostics are off by default.

The human-readable table is in `docs/privacy/defaults.md`. If a value changes,
the schema decision, documentation, presets and validator checks change in the
same commit.

## Dependencies

- `data/schemas/` for validation.
- `core/configuration` (planned) for loading and policy application.
- `privacy/privacy-presets` (planned) for preset expansion.

## Status

Scaffold only. No runtime loads these defaults yet. `privacy-presets.json` and
`configuration.json` are validated by `tools/validators/validate_scaffold.py`.
