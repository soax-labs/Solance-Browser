# Templates (`data/templates/`)

## Purpose

Starter files that users or theme authors copy and edit locally. Templates must
be valid by construction, contain no executable code and require no build step.

## Contents

| Path | Purpose | Status |
| --- | --- | --- |
| `theme/` | Minimal declarative theme package with a valid `theme.json` | Scaffold and schema-validated |

Future templates may include a minimal user configuration and customisation
package starters. Add a schema and validation check before adding a template.

## Rules

- Templates never contain secrets, remote URLs or executable content.
- Editing a template changes no browser state until the user imports or selects
  the resulting local package.
- Copy the directory, give it a new theme ID and edit tokens. Do not edit files
  under `data/` in place; those are application defaults.

## Dependencies

- `data/schemas/theme.schema.json`
- `docs/api/theme-api.md`

## Status

The theme template exists and validates. No theme loader exists yet.
