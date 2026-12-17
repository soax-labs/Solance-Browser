# ADR-0004: Local-First Profiles with Optional, Replaceable Sync

- Status: Accepted
- Date: 2026-12-16

## Context

Ownership requires user data to remain accessible on the device. Normal browser
use must never require an account or a Solance-operated service. Some users
still want to move data between devices, so sync must be possible without
making it mandatory or tying data to one provider.

## Decision

- Every profile is a complete local data set. All features except explicitly
  remote services work offline.
- Account creation is optional and is never required for normal operation.
  Identity begins as a local identity.
- Sync is disabled by default. Enabling it is an explicit action for a profile
  or selected data classes.
- Sync uses a provider contract under `sync/providers`. A provider can be a
  self-hosted service, a file/removable-media transport or a third-party
  service, subject to the same contract.
- Encryption and selective sync are designed as part of the contract, not
  added by a provider after the fact. The exact end-to-end encryption design is
  unresolved.
- Disabling or removing a provider must leave local data intact.
- Sync providers must not receive data classes the user did not select.

## Alternatives considered

- **Account-first browser:** violates ownership and offline operation.
- **Solance cloud as the only sync backend:** creates lock-in and a mandatory
  service.
- **No sync at all:** simple, but rejects a legitimate user need and weakens
  portability across devices.

## Consequences

- Sync conflict resolution and encryption need careful design because multiple
  providers and offline edits are expected.
- The interface must clearly show what is local, what is syncing and to where.
- Provider code is untrusted with respect to local data except for the selected
  data classes and derived metadata.
- Tests must cover offline operation, provider removal and partial sync.

## Follow-up

Choose a sync data format, conflict model, metadata protection and encryption
scheme in a separate ADR before M7.
