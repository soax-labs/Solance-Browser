# Data Ownership Boundaries

**Status:** design baseline. Storage paths and formats are not implemented yet.
This document defines which data class owns what; operational details are in
[`../ownership/architecture.md`](../ownership/architecture.md).

## 1. Why boundaries are explicit

A user must know which data belongs to them, which data belongs to the
installation, which data is disposable and which data should never leave the
device. These boundaries drive export, backup, cache clearing, deletion and sync
behaviour. Without them, "clear my data" and "export everything" have ambiguous
meanings.

## 2. Data classes

| Class | Owner | Examples | Exportable | Backed up by default | Sync candidate | Delete on clear-data |
| --- | --- | --- | --- | --- | --- | --- |
| User-generated data | User | Bookmarks, tags, history, downloads records, notes, saved passwords, open sessions, workspaces, user styles, user scripts, extensions, themes | Yes, per class | User choice | Only if selected | Only on explicit selection |
| User configuration | User | Global, profile, workspace, site and session configuration; privacy choices | Yes, without secrets | User choice | Optional per class | No, unless profile reset is chosen |
| Private-browsing data | Session | History, cookies, cache and form data from private windows | No | No | No | Automatically when the private session ends, subject to Gecko semantics |
| Application data | Installation | Binaries, bundled lists, built-in themes, localisation, defaults | Not as user data | Reinstalled with app | No | Replaced on update/uninstall |
| Cached content | Derived | HTTP cache, code cache, shader cache, thumbnails, favicons, rendered snapshots | No, except favicons or similar records if explicitly treated as user data | No | No | Yes, by category |
| Temporary/runtime data | Installation or session | Locks, sockets, IPC state, temporary files, crash dumps, unsent diagnostics | Crash dumps only by explicit action | No | No | Removed on exit or clear; crash dumps require separate consent |
| Secrets and keys | User, protected by OS or crypto store | Password-store keys, encryption keys, sync keys, tokens | Never in plain exports | No; recovery design required | No | On explicit security reset or profile deletion |
| Anonymous product metadata | Installation | Version, build ID, installed package manifest | N/A | No | No | On uninstall |

## 3. Storage roots

At a logical level the product separates four roots. Platform modules map these
roots to operating-system conventions; the exact path rules are an open
decision.

| Logical root | Contents | Survives uninstall | Included in profile export |
| --- | --- | --- | --- |
| Application root | Program files, bundled resources, defaults | No | No |
| Profile root | User-generated data, configuration, extension state, local identity | Usually yes unless the user removes it | Yes, per selected data class |
| Cache root | Cached content that can be regenerated | No | No |
| Runtime root | Locks, sockets, temporary state, crash staging | No | No |

No user-owned data may live only in the cache or runtime root. No cache data may
be presented as a backup. Secrets must use the secure-storage boundary; storing
them in ordinary configuration is forbidden.

## 4. Private browsing boundary

Private sessions must not write private-browsing history, cookies or cache into
persistent user data. Some operating-system artifacts (swap, crash dumps, DNS
cache, network logs, files downloaded explicitly) are outside the browser's
control. The interface and documentation must state this limit.

## 5. Deletion levels

Deletion has three distinct meanings that must never be conflated in the UI:

1. **Remove from Solance:** removes records from the profile and indexes. Other
   copies (backups, sync, exported files, operating-system snapshots) remain.
2. **Clear selected categories:** removes the selected class from the active
   profile, for example cookies and cache but not bookmarks.
3. **Purge / secure erase attempt:** overwrites or discards storage where
   technically possible. It is best-effort on SSDs, copy-on-write file systems,
   snapshots and backups, and must be described as such.

Deleting a profile must first cancel its background jobs, close its windows and
release its locks. A partial deletion must be reported, not hidden.

## 6. Rule for new features

Every new feature must declare:

- which data class it creates or reads;
- where it stores data (profile, cache, runtime, secure store or none);
- whether it exports, syncs or sends data;
- what deletion and backup do to it;
- its default network behaviour.

A feature that cannot answer these questions is not ready for implementation.
