# Data Formats

**Status:** partial. Only configuration, privacy presets and theme manifests
have schema files in this layout phase. They describe data; no runtime
importer/exporter uses them yet.

## Format rules

- Every persisted user-data format carries a format identifier or is identified
  by its file extension, a schema version and a documented schema.
- Readers reject unknown newer versions and migrate supported older versions.
- Importers treat files as untrusted: validate, limit size and record count,
  and never follow paths outside the package.
- Formats are independent of the running browser version wherever practical.
- No documented format contains credentials or keys unless explicitly marked as
  a protected secret format.
- Exports include a manifest and integrity checksums once the export container
  is designed.

## Current schema files

| Format | File | Schema | Status |
| --- | --- | --- | --- |
| Layered configuration | `.json` | `data/schemas/configuration.schema.json` | Schema and defaults scaffolded; loader planned |
| Privacy presets | `data/defaults/privacy-presets.json` | `data/schemas/privacy-preset.schema.json` | Schema, defaults and cross-check validator scaffolded |
| Theme package manifest | `theme.json` | `data/schemas/theme.schema.json` | Schema and template scaffolded; package loader planned |

## Planned formats

| Data class | Planned interchange format | Status | Notes |
| --- | --- | --- | --- |
| Full profile export | Versioned container with `manifest.json` and one file per data class | Unresolved | Container, archive format, checksums and selective-export layout need an ADR |
| Bookmarks | Native JSON plus cross-browser HTML import/export | Planned | HTML format enables import/export with other browsers; exact field mapping and folder handling are open |
| History | Versioned JSON lines or a documented JSON document | Planned | Must handle large histories and time zones; exact format open |
| Open sessions and workspaces | Versioned JSON | Planned | Must not include private-window data; tab URLs can be sensitive, so optional encryption is recommended |
| Downloads records | Versioned JSON | Planned | Records are not files; paths may be platform-specific and must be sanitised on import |
| Saved passwords | Protected Solance export; cross-browser password CSV import | Unresolved | Plain export of secrets is forbidden by default; CSV import needs a warning and secure handling |
| Extensions list | Versioned JSON listing IDs, versions, sources and granted permissions | Planned | Reinstalling extensions requires user consent and source access; permission grants are not silently restored |
| Themes and customisation packages | `theme.json` plus assets; future package manifest | Partially scaffolded | Theme manifest is defined; full customisation package schema is planned |
| Configuration export | Layered configuration JSON without secrets | Schema scaffolded | Preserve layers; do not flatten unrelated scopes |
| Sync records | Provider-neutral sync envelope | Unresolved | Depends on ADR for sync encryption and conflict resolution |
| Backups | Protected export container | Unresolved | May reuse the full export container; encryption and recovery need design |

## Firefox profile import

Solance uses Gecko and may share some storage formats with Firefox at a pinned
revision. That does not by itself make direct Firefox profile import safe or
supported: schema versions, extensions, add-on state, preferences and account
coupling differ. Import adapters must be explicit and tested against real
Firefox versions before compatibility is claimed.

## Security notes

- Treat JSON configuration, history, bookmarks, session data and backups as
  sensitive. They can reveal identity, interests and browsing patterns.
- Do not log raw imported records on error. Report class, record index or
  validation path instead.
- Never execute code from an imported customisation, theme, extension list or
  configuration file.
