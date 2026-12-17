# Extension Architecture

**Status:** design baseline. No extension manager, permission store or custom API
exists. Gecko WebExtensions support is planned through the pinned Gecko overlay.

## 1. Two API surfaces

### Gecko WebExtensions

Gecko provides the WebExtensions runtime, sandbox, manifests, API schemas and
`ExtensionAPI` implementations for standard `browser.*` APIs and supported
compatibility behaviour.

- Solance treats these APIs as part of Gecko, not as Solance inventions.
- The available API set and manifest version depend on the pinned Gecko
  revision and must be documented against that revision.
- Solance adds manager UI, permission presentation, policy controls and
  install/update policy around them.

### Solance APIs

Solance-specific capabilities use a separate API namespace implemented as
in-tree WebExtension API definitions.

- The namespace is reserved for Solance; the exact name and permission strings
  are not yet defined.
- APIs are implemented in reviewed code inside the overlay using Gecko's API
  implementation mechanism (extension API schemas plus implementation code).
- Each API declares the permission it requires and the extension contexts in
  which it is available.
- APIs never expose raw XPCOM, raw Gecko preferences, arbitrary profile paths,
  process handles or unsandboxed code execution.
- Gecko WebExtensions APIs are never redefined with different semantics under
  the Solance namespace.

## 2. Subsystem map

| Module | Responsibility |
| --- | --- |
| `extensions/api` | Solance API definitions, schemas, versioning and permission declarations |
| `extensions/runtime` | Bridge between Solance services and Gecko's extension host |
| `extensions/manager` | Installed extension inventory, enable/disable, inspect and user settings |
| `extensions/installation` | Validate packages, preview permissions, install, update and remove |
| `extensions/permissions` | Permission records, prompts, grants, optional permissions and revocation |
| `extensions/sandbox` | Sandbox policy contract with Gecko; tests that no privileged access leaks |
| `extensions/lifecycle` | Load, suspend, reload, disable, uninstall and profile-move handling |
| `extensions/compatibility` | Browser/API/schema compatibility checks and migration warnings |
| `extensions/developer-tools` | Temporary local loading, inspection, logs and debugging workflow |
| `extensions/distribution` | Optional source registry, local packages and distribution policy |
| `extensions/documentation` | Generated API reference and author guides |

## 3. Installation, update and removal

1. **Source:** user-selected local package, or a source the user explicitly
   enables. Third-party sources are off by default. No source is contacted at
   startup.
2. **Validation:** package structure, manifest, signature if required, size
   limits, compatibility, requested permissions and API availability.
3. **Consent:** show data access, host permissions and custom capabilities in
   plain language. Installation does not grant anything beyond the confirmed
   set.
4. **Install:** copy into a managed extension directory, record source, version,
   permissions and integrity metadata.
5. **Update:** only from the same confirmed source or by user-selected package.
   Silent remote updates happen only when the user enabled a source that
   provides updates. A permission increase requires fresh consent.
6. **Remove:** stop contexts, revoke permissions, delete extension files and
   offer deletion of extension-stored data. Removal never deletes unrelated
   browsing data.

Failed validation or signature checks block installation with a reason.

## 4. Permission model

- Default deny. An extension gets only what the user granted.
- Permissions are shown before install and before enabling an optional
  permission.
- Host permissions are scoped to origins where the API allows it. Broad host
  access must be described as such.
- Permission use is checked at call time, not only at install time. A revoked
  permission immediately removes capability.
- Revocation reloads or disables the extension if it cannot continue. The UI
  explains what stopped and why.
- Permissions are stored separately from the extension package, so an update
  cannot silently carry over a grant to a new permission.
- A privacy preset may limit what an extension can observe. The user must see
  when an extension request conflicts with a privacy setting; Solance never
  weakens privacy to satisfy an extension silently.
- High-risk capabilities (for example anything resembling broad history,
  download, proxy or browser-control access) require a dedicated review and
  explicit plain-language explanation.

## 5. Sandbox and privilege boundary

Extensions run in Gecko's WebExtensions sandbox. Solance does not load
extensions into privileged chrome, does not expose chrome DOM to content
scripts and does not give extensions direct file-system access beyond
user-selected files.

Custom API implementations are part of the trusted computing base. They must:

- validate every argument and limit result size;
- check the caller's extension ID and granted permissions;
- avoid returning raw internal objects, paths or handles;
- redact secrets and respect private-session boundaries;
- log security-relevant failures locally without sensitive data.

## 6. Compatibility

Compatibility checks cover:

- manifest version and Gecko support at the pinned revision;
- required APIs, optional APIs, custom API version and permissions;
- minimum and maximum tested Solance version;
- unsupported manifest keys or permissions;
- requested capabilities disabled by policy or not yet available.

The manager must show "works with limitations" instead of pretending full
compatibility. Unknown newer API versions are rejected. Older custom API
versions are migrated by the API layer when a safe migration exists.

## 7. Distribution

- Local installation is user-initiated and enabled by default.
- Optional third-party distribution sources require explicit opt-in per source,
  with the URL and trust implications shown.
- Signing requirements, source verification and update metadata are open
  decisions. Solance must not require an account to install or use extensions.
- No bundled extension is required for normal browser operation.

## 8. Developer tools

Developers need a documented local workflow: temporary load, inspect manifest
and permissions, view extension logs, test permission denial, simulate API
version mismatch and package for installation. Developer tools must not bypass
permission checks. Developer mode is local and off by default for normal users.

## 9. Open issues

See `docs/development/unresolved-decisions.md`: custom namespace and permission
identifiers, WebExtension API parity, signing, third-party source policy,
extension data export/deletion, update channel behaviour and review process for
custom APIs.
