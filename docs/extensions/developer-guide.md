# Extension Developer Guide

**Status:** planned workflow. No extension runtime, CLI or API exists yet. Commands
and API names below are not implemented.

## 1. What you will build against

An extension uses:

1. **Standard Gecko WebExtensions APIs** available at the pinned Gecko revision.
2. **Solance APIs** under a reserved namespace, only where standard APIs cannot
   provide the capability safely.

Solance APIs are not a back door to Firefox or Gecko internals. If an API is not
documented in `docs/extensions/` and `docs/api/`, it is not available.

## 2. Planned author workflow

1. Create an extension directory with a WebExtension manifest and source files.
2. Develop locally using the developer tools (`extensions/developer-tools`) to
   load the package temporarily and inspect permission requests.
3. Test with permissions denied, revoked and only partially granted. An
   extension must handle denied permissions without crashing or bypassing the
   denial.
4. Validate the manifest and package against the compatibility rules.
5. Package for local installation. Distribution through an optional third-party
   source requires that source to be explicitly enabled by the user.

Exact commands, manifest schema additions, packaging format and signing steps
will be documented when implemented. The project will not publish example
commands that do not work.

## 3. Permission rules for authors

- Request the smallest permission set. Explain each permission in user-facing
  text.
- Treat optional permissions as optional. Do not block core function when an
  optional permission is denied.
- Do not assume a permission is permanent. Check the result of API calls and
  handle revocation.
- Do not collect browsing data unless it is required for the stated feature and
  disclosed to the user. Follow the project's privacy rules.
- Do not try to infer identities across sites, evade privacy presets or
  fingerprint users.
- Custom API access is granted per permission. There is no wildcard privilege
  escalation.

## 4. Sandbox assumptions

- Extension code runs sandboxed by Gecko.
- Background, content-script and extension-page contexts have different
  privileges. Do not expect chrome privileges in any of them.
- A content script sees web content as untrusted input. Do not pass web content
  into privileged APIs without validation.
- User scripts and themes are different mechanisms. An extension cannot install
  or enable them without explicit user action through their own flows.

## 5. Compatibility and update expectations

- Declare the browser versions and API versions you require.
- An update that adds a permission must ask the user again. Do not assume old
  grants carry over to new permissions.
- Handle "works with limitations" states where an API is unavailable.
- Removing your extension must not leave the browser in a broken state. Clean up
  your own stored data or let the manager offer removal of extension data.

## 6. Documentation and review

Custom Solance API definitions need:

- purpose, permission, contexts and return/error shape;
- privacy impact and network impact;
- security review for argument validation and privilege boundary;
- tests for granted, denied and revoked permissions;
- versioning and migration plan.

A developer preview API is not a stability promise. Breaking changes require a
new API version and a documented deprecation period.
