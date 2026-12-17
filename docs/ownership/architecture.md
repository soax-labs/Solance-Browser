# Ownership Architecture

**Status:** design baseline. No export, import, backup, encryption or deletion
code exists yet. Data-class definitions are in
[`../architecture/data-boundaries.md`](../architecture/data-boundaries.md).

## 1. Requirements

- Every profile is a complete local data set and works offline.
- Users can inspect where their data lives.
- Users can export supported personal data in documented formats.
- Users can import supported data from other browsers.
- Backups are created where the user chooses and remain under user control.
- Optional encryption protects sensitive data at rest and in backups, with
  honest limits.
- Sync is optional, disabled by default and not tied to one provider.
- Account creation is never required for normal operation.
- Users can permanently delete data and understand what remains elsewhere.
- Data formats are documented and versioned.

## 2. Local-first storage

A profile contains user data and settings. It is portable between supported
installations of the same or newer schema version, subject to platform path and
permission differences. Profiles are not tied to a Solance account or device
identifier.

Logically, Solance uses the four roots from the data-boundaries document:
application, profile, cache and runtime. Platform modules implement the mapping
to Windows, Linux, macOS and, if in scope, Android. A user may choose a custom
profile root; the browser must validate permissions, avoid network shares with
unsafe locking assumptions and warn about unsupported file systems.

The profile manager owns profile discovery, creation, naming, locking, switching
and repair. Seamless switching is not required in the first implementation; a
restart is acceptable if documented.

## 3. Export

Export is class-based. The user selects classes such as bookmarks, history,
downloads records, saved passwords, extensions list, themes, configuration,
workspaces and sessions. An export contains:

- a manifest with format version, creation time, selected classes and schema
  versions;
- one file per data class in a documented format;
- integrity metadata (for example checksums) to detect corruption;
- no secrets in plain configuration. Password and key export is a separate,
  explicit, protected operation whose design is unresolved.

Export never uploads data and never contacts a remote service. Writes are atomic
and the result is verified before the user is told the export succeeded. Cache,
temporary and private-browsing data are not exported. Some derived metadata may
still be present inside user data and must be documented.

## 4. Import

Import must handle untrusted and broken files without corrupting an existing
profile. The flow is:

1. Detect format and version; refuse unknown or newer incompatible formats with
   a clear message.
2. Validate and parse into a staging area with size and record limits.
3. Show a preview: what will be added, merged or skipped, and conflicts.
4. Apply only after explicit confirmation; keep a rollback snapshot for the
   affected classes where practical.
5. Report skipped records and errors. Never silently discard data.

Cross-browser import adapters live in `ownership/data-import`. Importing from a
Firefox profile or another browser depends on format details that are not yet
designed. The project must not claim full compatibility before tested importers
exist.

## 5. Backup and restore

Backup is a user-triggered export of selected classes to a user-chosen
destination, optionally encrypted. Automatic backup to a cloud folder is not a
default feature and must never be configured silently.

Restore validates the backup manifest, integrity and format version, then uses a
staged restore with conflict handling. A backup can be incomplete by user
choice; restore must report which classes were present. Backups and exports
remain valid independently of the browser product.

## 6. Encryption

Sensitive data can be encrypted using reviewed operating-system or NSS/Gecko
primitives. Planned scope:

- optional encryption of profile data at rest;
- encryption of backups and exports that contain secrets or sensitive history;
- separate sync encryption keys, designed with the sync provider contract.

Threat model limits must be shown: encryption at rest does not protect an
unlocked profile, a compromised running browser, keystrokes, screen contents or
data already copied elsewhere. Key recovery design is unresolved; the project
must not offer encryption with no documented recovery path.

## 7. Sync

Sync is an optional transport for selected user data classes. It is off by
default. Providers implement a contract under `sync/providers`; the local
profile remains authoritative and fully usable when sync is disabled or removed.
Disabling sync never deletes local data. Removing a provider must leave local
data intact and stop future transfers.

End-to-end encryption, metadata minimisation, conflict resolution, selective
sync and provider trust are separate design work. See ADR-0004.

## 8. Deletion

Deletion is explicit and class-aware. The ownership deletion service:

1. Rejects deletion while dependent jobs or windows still use the profile.
2. Releases locks and stops background writers before removing files.
3. Removes only the selected data classes, or the whole profile after
   confirmation.
4. Records what was removed locally and reports partial failures.
5. Explains what it cannot delete: backups, exports, sync copies, OS snapshots
   and media-level remnants.

"Clear browsing data" in privacy and "delete profile" in ownership use the same
deletion primitives. Secure-erase wording is used only with its limitations.
Uninstall must ask whether to keep or remove the profile, with the safe default
being to keep user data.

## 9. Data formats

Formats are versioned and documented in [`formats.md`](formats.md). A change to
a persisted user-data format needs a schema, a migration and portability tests.
The configuration format is already defined at schema version 1; other formats
remain planned.

## 10. Defaults

| Setting | Default |
| --- | --- |
| Profile location | Operating-system default profile root |
| Profile encryption at rest | Off |
| Sync | Off |
| Sync provider | None |
| Automatic export/backup | None |
| Remote backup | Not supported |
| Data upload | None |
