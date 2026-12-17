# ADR-0006: Privacy-Safe Defaults and No Hidden Network Activity

- Status: Accepted
- Date: 2026-12-16

## Context

Privacy is a foundational requirement. Many browsers enable telemetry, remote
lookup services, search suggestions, prefetching or account services by
default. Solance must not silently send data or depend on a remote service.
Some security features and updates normally use remote services, so their
defaults need an explicit decision.

## Decision

- No remote telemetry. The default telemetry mode is `off`.
- Crash report submission is `off` by default. Any future submission requires
  explicit, informed consent for the specific report.
- No remote service is enabled without a documented default and user consent.
  This includes search suggestions, remote safe-browsing lookups, remote
  tracker-list updates, account services and sync.
- Tracker lists and default resources are bundled with the product. Remote list
  updates are opt-in and disclose the source.
- No default remote search provider is selected. Search setup asks the user or
  uses an explicitly configured provider.
- DNS uses the system resolver by default. No Solance-operated resolver exists.
  Selecting DoH is an explicit user choice and names the resolver.
- Speculative network activity (DNS prefetch, preconnect, link prefetch) is off
  by default.
- Safe browsing remote reputation checks are off by default until an explicit,
  disclosed provider is chosen. The security trade-off is explained in the UI.
- Updates are a planned, documented network exception once release channels
  exist. Update checking must be described and controllable; its exact default
  and mechanism are unresolved.
- Documented privacy defaults live in `data/defaults/` and
  `docs/privacy/defaults.md`. Changing a default requires an ADR and privacy
  regression tests.
- No feature may promise absolute anonymity or complete fingerprinting
  protection.

## Alternatives considered

- **Firefox-like defaults with remote services enabled:** conflicts with the no
  hidden remote dependency rule.
- **Strict privacy by default for every control:** breaks many sites and pushes
  users to disable protection entirely.
- **Local-only safe browsing with bundled lists:** attractive, but no maintained
  list and update plan exists yet.

## Consequences

- Some security features have lower default coverage than mainstream browsers
  until the user opts in. This must be stated honestly.
- Startup must not require network access.
- Tests must detect unexpected network endpoints in default builds.
- Update policy needs a separate decision that balances security with the
  no-silent-network rule.

## Follow-up

Audit all Gecko network-capable features during M1. Record a network activity
inventory and add privacy regression tests for every enabled endpoint.
