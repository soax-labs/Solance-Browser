# Extension Compatibility

**Status:** policy baseline. No compatibility checker exists yet.

## 1. API ownership

| API surface | Owner | How it is documented | Stability |
| --- | --- | --- | --- |
| `browser.*` standard WebExtensions APIs | Mozilla/Gecko | Pinned Gecko revision documentation | Follows Gecko; changes with upstream |
| Gecko-supported compatibility namespaces | Mozilla/Gecko | Pinned Gecko documentation | Follows Gecko; not a Solance promise |
| Solance custom APIs | Solance | `docs/extensions/` and `docs/api/` once defined | Versioned by Solance; no name reserved as final yet |
| Pref/XPCOM/chrome internals | Mozilla internal or Solance private | Not an extension API | Never exposed to extensions |

Solance does not publish a copy of Gecko API documentation that can drift from
the pinned revision. The manager and developer tools point to the API set
available in the running build.

## 2. Compatibility checks at install and load

- **Manifest version:** must be supported by the pinned Gecko revision.
- **Required APIs:** missing required API means incompatible.
- **Optional APIs:** missing optional API marks the extension compatible with
  limitations if the extension declares it optional.
- **Custom API version:** unknown newer version is rejected; supported older
  version may be migrated.
- **Browser version:** respect declared minimum/maximum tested versions. Do not
  claim support for a version that was not tested.
- **Permissions:** unsupported, locked or too-broad permissions block install
  or require user-visible limitation.
- **Signature/source:** follows distribution policy; unsigned local installation
  is a user-initiated developer action, not a default for every source.

## 3. Manifest and policy restrictions

Solance may reject an extension that tries to:

- include executable native components in an unsupported way;
- use permissions that conflict with a locked policy;
- override security-critical browser UI or update flows;
- escape path containment or install files outside its managed directory;
- silently change privacy defaults or another extension's permissions.

Restrictions must be documented before they are enforced, with a clear error in
the manager. The project must not advertise Firefox add-on compatibility as a
blanket promise. Many Firefox extensions will work; some rely on APIs, policies
or UI that Solance changes or removes.

## 4. Versioning policy

- Custom APIs use explicit versions in their definitions and documentation.
- Adding optional fields or new permissions is a minor change.
- Removing or changing meaning requires a new API version and migration notes.
- Deprecation needs a documented period and a way for the manager to report
  affected extensions.
- Security fixes may disable a dangerous API immediately, even if that breaks an
  extension. The user must be notified.

## 5. Open compatibility decisions

- Reserved namespace and permission names.
- Supported WebExtension manifest versions at launch.
- Whether a Firefox add-on compatibility mode is offered.
- Signing and third-party source policy.
- Handling of extensions that request capabilities overlapping privacy presets.
