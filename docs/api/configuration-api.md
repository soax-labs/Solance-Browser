# Configuration API

**Status:** design contract for schema version 1. The schema and default files
exist. No loader, writer, migration engine or code API exists yet.

## 1. Format

Configuration is UTF-8 JSON. Every file has an integer `version`. Schema version
1 is defined by `data/schemas/configuration.schema.json`. Unknown keys are
rejected. Secrets, passwords, tokens and private keys are never stored in
configuration files.

The default settings are in `data/defaults/configuration.json`. A minimal new
profile copies defaults; it does not rewrite the built-in files.

## 2. Scopes

| Scope | Logical location | Lifetime | Typical contents |
| --- | --- | --- | --- |
| Built-in defaults | Application root | Replaced on update | Complete safe defaults for every known setting |
| Global user | Profile root or shared user root | Persistent | Cross-profile appearance and behaviour |
| Profile | Profile root | Persistent | Privacy, ownership, extensions and profile-specific behaviour |
| Workspace | Profile workspace data | Persistent | Workspace/tab/layout preferences |
| Site | Profile site data, keyed by origin | Persistent | Per-site exceptions and permissions |
| Session | Memory | Until exit | Temporary overrides made in the current session |

A setting's schema definition declares which scopes accept it with the
`x-solance-scopes` annotation. A scope that does not accept a key must reject
it. For example, `ownership.profile_root` is global/profile only, and site
layers may contain only site-applicable privacy, permission, appearance or
extension keys.

Site keys are derived from an origin (scheme, host, port) and must respect
public-suffix rules. A site file must not be able to grant itself access to a
different origin.

## 3. Precedence

From lowest to highest priority for a single key:

1. Built-in defaults (`data/defaults/configuration.json`).
2. Global user configuration.
3. Profile configuration.
4. Workspace configuration.
5. Site configuration for the current origin.
6. Session override.

After merging, policy locks are applied. A lock is a constraint, not just a
higher layer:

- A locked key always takes the policy value for every user layer and scope.
- An attempt to write a different value is rejected with a diagnostic.
- Two policies that lock the same key to different values are a configuration
  error. The loader rejects the conflicting policy and reports it; it does not
  pick a winner by guessing.
- Removing a lock does not delete user layers; previous user values become
  effective again.

Privacy-preset expansion is ordinary configuration data, not a hidden layer.
When `privacy.preset` is `standard` or `strict`, the preset's listed fields must
match the shipped preset. Editing any preset-controlled field sets
`privacy.preset` to `custom`. Presets never override policy locks.

## 4. Merge and conflict rules

- Objects merge recursively, key by key.
- Arrays and scalar values replace the lower value completely. Arrays are never
  concatenated implicitly.
- An absent key inherits from the next lower layer.
- `null` is valid only where the schema permits it and has the documented
  meaning, for example `privacy.dns.resolver_url: null` means no resolver URL.
- Unknown keys, wrong types, invalid enum values and scope violations reject the
  whole layer containing them.
- A rejected layer is isolated. Other valid layers still apply.
- A missing or invalid file is not an instruction to disable protection.

## 5. Validation and invalid-configuration recovery

Validation runs on load, on write and on import:

1. Parse JSON without duplicate-key acceptance where the parser allows control.
2. Check `version`; migrate supported older versions; refuse newer versions.
3. Validate against the schema and scope annotations.
4. Apply policy constraints and preset consistency checks.
5. Resolve effective values.
6. Record diagnostics for the user.

Recovery rules:

- Keep the last known good copy of each layer before atomic replacement.
- If a layer is invalid, keep it for inspection but do not apply it. For
  privacy-critical keys, effective values fall back to documented privacy
  defaults, never to a weaker value.
- For non-privacy keys, fall back to the next valid lower layer.
- Show a local, non-blocking diagnostic and let the user open the invalid file.
- Never rewrite or delete an invalid file silently.

Writes use a temporary file in the same directory, flush, then atomically
rename. File permissions must prevent access by other users where the platform
supports it. Concurrent writers are detected with a profile lock; last-writer
wins is not acceptable inside the browser.

## 6. Versioning and migrations

- `version` is an integer and applies to the whole file.
- A migration transforms one version to the next and has tests for valid,
  partial, unknown-key and malformed inputs.
- Before migration, back up the original file. Migrations are atomic and
  idempotent.
- Migrations never add a remote service, relax a privacy default or remove a
  user lock. Such changes need an ADR and explicit user action.
- Migration code lives in `data/migrations/`; migration tools live in
  `tools/migration-tools/`.

## 7. Conceptual code API

The interface and extensions use a typed facade, not Gecko preferences. The
names below are provisional and not implemented:

```text
getLayer(scope) -> validated layer or error
getEffective(scope, keyPath) -> value + source layer
set(scope, keyPath, value) -> validation/policy result
removeOverride(scope, keyPath) -> result
exportLayers(scopes, classes) -> document
importLayers(document, mode) -> preview + result
subscribe(changeFilter) -> typed change events
```

Rules:

- Reads return the effective value and the layer that supplied it, so the UI can
  explain why a setting is locked or overridden.
- Writes validate before persistence and publish an event only after success.
- Events contain old and new values only to authorised in-process consumers,
  not to web content.
- Import previews never apply changes immediately.
- The API must not expose Gecko preference names. `engine/gecko/preferences`
  maps validated keys to supported Gecko settings and reports unsupported keys.

## 8. Import and export

- Export writes selected layers as versioned JSON using the same schema. It
  includes no secrets.
- Import validates, shows a preview of changed keys and policy conflicts, then
  applies the chosen layers atomically per file.
- Exporting a site layer must not include unrelated browsing history.
- A config export is not a full profile backup; see `docs/ownership/formats.md`.

## 9. Templates and defaults

- `data/defaults/configuration.json`: complete schema-version-1 default.
- `data/templates/`: future starter files for a custom theme and user
  configuration. Templates are copied, validated and edited locally.
- Changing a default requires an ADR for privacy-affecting values and a version
  or migration decision where existing profiles could change behaviour.

## 10. Open issues

- Exact OS paths for global and profile configuration.
- Whether workspace scope ships before M5.
- Detailed JSON Schema for customisation packages and user scripts.
- Performance target for large site-override sets.
- Atomic-write behaviour on network file systems.
