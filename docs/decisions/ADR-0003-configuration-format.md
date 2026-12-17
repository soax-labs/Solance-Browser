# ADR-0003: Versioned JSON Configuration with Layered Precedence

- Status: Accepted
- Date: 2026-12-16

## Context

Configuration must be human-readable, validatable, versioned, migratable and
layered by scope. It must support global, per-profile, per-workspace, per-site
and feature-specific settings, plus privacy presets. Gecko preferences cannot
be the public format because they are internal, unstable and unable to express
all Solance scopes.

Both TOML and JSON were acceptable preferences.

## Decision

Use UTF-8 JSON as the canonical configuration format:

- every file has an integer `version`;
- schemas use JSON Schema 2020-12 and reject unknown keys;
- precedence from lowest to highest is: built-in defaults, global user,
  profile, workspace, site, session overrides;
- policies are constraints that can lock keys; a lock wins over user layers;
- objects merge recursively; arrays and scalars replace lower values;
- absent keys inherit; explicit `null` is allowed only where the schema gives it
  a defined meaning;
- invalid layers are isolated and reported; privacy-critical keys fail closed
  to documented privacy defaults;
- migrations are ordered, versioned and written under `data/migrations/`;
- exports and imports use the same schema, and secrets never live in
  configuration.

JSON was chosen over TOML because it has one mature schema and validation
ecosystem shared by configuration, data exchange and tooling. TOML was rejected
as the canonical format because there is no equally standard schema ecosystem,
and supporting both formats would create two sources of truth.

Precedence and merge rules are documented in
[`../api/configuration-api.md`](../api/configuration-api.md).

## Alternatives considered

- **TOML only:** pleasant to edit, but weaker standard validation and no schema
  reuse for export formats.
- **Gecko preferences as configuration:** unstable, not portable, no clean
  layering or schema.
- **YAML:** more ambiguous types and parsing edge cases.
- **Both TOML and JSON:** duplicate semantics, conversion bugs and precedence
  ambiguity.

## Consequences

- JSON has no comments. Explanations belong in schemas, defaults and docs.
- The UI and tools must preserve unknown settings only after schema validation;
  unknown keys are rejected by design.
- Every new setting requires a schema version decision, a default and tests.
- A reasonable JSON editor is sufficient for advanced users; a graphical editor
  is provided by `customisation/configuration-editor`.

## Follow-up

Add migration fixtures and a round-trip export/import test suite in M2.
