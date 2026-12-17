# ADR-0005: Gecko WebExtensions Plus a Separate Solance API

- Status: Accepted for planning
- Date: 2026-12-16

## Context

Gecko already provides a sandboxed WebExtensions runtime. Solance needs
extension installation, removal, updates, permission inspection and revocation,
local installation and optional third-party sources. It also wants
browser-specific capabilities that standard WebExtension APIs do not expose.
Giving extensions unrestricted access or direct XPCOM access would break the
security model.

## Decision

Use two explicitly separated API surfaces:

1. **Gecko WebExtensions APIs:** the standard `browser.*` (and Gecko-supported
   compatibility) API set provided by the pinned Gecko revision. These are
   documented against that revision, not redefined by Solance.
2. **Solance extension APIs:** a separate, documented namespace implemented as
   audited in-tree WebExtension API implementations. The namespace and exact
   permission identifiers are reserved but not yet defined. They never expose
   raw XPCOM, raw preferences or arbitrary file-system access.

Rules:

- Extensions run in Gecko's extension sandbox.
- Everything is denied unless declared in the manifest and granted by the user.
  Host permissions are scoped to origins where possible.
- Install-time permissions and runtime optional permissions are both shown in
  plain language. Permission increases require consent.
- Revoking a permission immediately removes the API access. The extension is
  reloaded or disabled if it cannot continue safely.
- Local package installation is user-initiated. Remote third-party stores are
  disabled by default and require explicit opt-in per source.
- Compatibility checks cover manifest version, API availability, minimum/maximum
  browser version and unsupported permissions.
- Custom API implementations live in `engine/gecko/integration/` and are
  reviewed as security-sensitive code.

## Alternatives considered

- **Allow extensions to use privileged chrome APIs:** unacceptable privilege
  escalation.
- **Only standard WebExtensions:** safer and simpler, but blocks documented
  Solance-specific customisation and privacy features.
- **A new extension runtime outside Gecko:** duplicates sandboxing and
  WebExtensions infrastructure.

## Consequences

- Solance APIs add maintenance and review cost, and need their own permission
  tests and API versioning.
- Some Firefox WebExtension APIs may expose capabilities that conflict with
  privacy presets. The permission model must define how those interact.
- Third-party distribution and signing policy remain open.

## Follow-up

Define the custom namespace, permission names, API versioning and signing policy
in separate ADRs before M6.
