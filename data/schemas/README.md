# Schemas (`data/schemas/`)

## Purpose

Defines the versioned JSON Schemas for data that Solance reads, validates,
persists or exports. Schemas are the single source of truth for structure,
types and allowed values. Prose documentation explains semantics and precedence.

## Files

| File | Schema version | Used for | Status |
| --- | --- | --- | --- |
| `configuration.schema.json` | 1 | Global, profile, workspace, site and session configuration layers | Scaffold; validated by tooling, no runtime loader |
| `privacy-preset.schema.json` | 1 | Shipped `standard` and `strict` privacy presets | Scaffold; defaults validate against it |
| `theme.schema.json` | 1 | Theme package `theme.json` manifests | Scaffold; template validates against it |

## Rules

- Schemas use JSON Schema Draft 2020-12.
- Instance files are UTF-8 JSON with an integer `version`; unknown keys and
  unknown newer versions are rejected.
- Configuration files may be partial layers. Semantics that depend on the
  effective merged result, such as "DoH requires a resolver URL", belong in the
  loader contract in `docs/api/configuration-api.md`, not in per-layer schema
  checks.
- `x-solance-scopes` marks which configuration scopes accept a setting. It is an
  annotation and does not change JSON Schema validation.
- Secrets, passwords, tokens and keys are forbidden in these formats.
- Removing or changing the meaning of a property requires a schema version
  increase, a migration and updated tests.
- Schemas do not prove security. Parsers and importers still need size limits,
  path containment checks and untrusted-input tests.

## Dependencies

- `docs/api/configuration-api.md` and `docs/api/theme-api.md` define semantics.
- `data/defaults/` and `data/templates/` contain instances validated here.
- `tools/validators/validate_scaffold.py` checks schema validity and instances.

## Status

Schema files and validation tooling exist. No runtime loader or exporter exists.
