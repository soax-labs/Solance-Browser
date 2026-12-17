# Privacy Defaults

**Status:** documented defaults for schema version 1. They are not enforced yet
because no runtime exists. Normative values are in
`data/defaults/configuration.json` and `data/defaults/privacy-presets.json`.

## Default privacy controls

| Control | Config key | Default | Meaning and notes |
| --- | --- | --- | --- |
| Privacy preset | `privacy.preset` | `standard` | Balanced baseline described in `privacy-presets.json` |
| Tracker blocking | `privacy.tracker_protection.mode` | `standard` | Block known cross-site trackers from bundled lists. Strict is stricter; off disables blocking |
| Tracker list source | `privacy.tracker_protection.list_source` | `bundled` | Lists ship with the product; no list download at startup |
| Remote tracker-list updates | `privacy.tracker_protection.allow_remote_updates` | `false` | User must opt in; source must be disclosed |
| Third-party storage/cookies | `privacy.third_party_storage` | `partition` | Third-party storage is isolated per top-level site; `block` is available, `allow` is available |
| Fingerprinting protection | `privacy.fingerprinting_protection` | `standard` | Reduces common fingerprinting surfaces. Not complete protection; some sites may break in strict mode |
| Permission requests | `privacy.permissions.default_behavior` | `prompt` | No camera, microphone, location, notification or similar permission is granted by default |
| Third-party permission prompts | `privacy.permissions.block_third_party_prompts` | `true` | Third-party frames cannot show permission prompts by default |
| Remember permission choices | `privacy.permissions.remember_grants` | `true` | A user can allow or deny once; grants are visible and revocable per site. No grant exists before the user chooses |
| Referrer policy | `privacy.referrer.policy` | `strict-origin-when-cross-origin` | Sends a full URL only for same-origin requests; cross-origin gets origin only over HTTPS. Site overrides and `same-origin`/`no-referrer` are available |
| DNS mode | `privacy.dns.mode` | `system` | Uses the operating system resolver; Solance operates no resolver |
| DoH resolver URL | `privacy.dns.resolver_url` | `null` | Required only when the user chooses `doh`; no resolver is preselected |
| HTTPS-first navigation | `privacy.https_first` | `true` | Attempts HTTPS first and asks before any downgrade; it does not make an insecure site secure |
| Safe-browsing remote checks | `privacy.safe_browsing.mode` | `off` | Remote reputation checks contact a third party. Off until the user opts in and a provider is disclosed |
| Safe-browsing provider | `privacy.safe_browsing.provider` | `null` | No provider chosen by default |
| DNS prefetch | `privacy.network.dns_prefetch` | `false` | Reduces background DNS lookups |
| Speculative preconnect | `privacy.network.preconnect` | `false` | Reduces background connections |
| Link prefetch | `privacy.network.link_prefetch` | `false` | Reduces speculative page fetches |
| Telemetry | `privacy.telemetry.mode` | `off` | Allowed values are `off`, `local` and `remote-explicit`. Remote mode is never enabled silently and is not implemented yet |
| Crash report submission | `privacy.crash_reports.mode` | `off` | Submission requires explicit, report-specific consent when implemented |
| Search suggestions | `privacy.search_suggestions` | `false` | Typed characters are not sent to a search provider for suggestions |
| Clear on exit | `privacy.clear_on_exit.enabled` | `false` | Categories list is empty by default; clearing is manual unless enabled |
| Clear-on-exit categories | `privacy.clear_on_exit.categories` | `[]` | Explicit categories such as cache, cookies, history, downloads, form_data, site_data and sessions |
| Profile encryption at rest | `ownership.encryption.at_rest` | `off` | Optional. Mechanism and threat model are open decisions |
| Sync | `ownership.sync.enabled` | `false` | No sync provider by default; provider is `none` |
| Search provider | `search.provider` | `null` | No default remote provider. Setup asks the user or uses an existing explicit choice |
| Local developer diagnostics | `developer.diagnostics` | `off` | Optional local-only detail; never uploaded |
| Extension local install | `extensions.local_install` | `true` | User-initiated local packages only |
| Third-party extension sources | `extensions.third_party_sources` | `false` | Disabled until the user enables a specific source |
| Confirm extension permission changes | `extensions.confirm_permission_changes` | `true` | Permission increases require consent |

## Preset comparison

Preset-controlled fields expand as follows. Fields not listed here keep their
documented defaults. Editing a preset-controlled field changes the preset to
`custom`.

| Field | `standard` | `strict` |
| --- | --- | --- |
| Tracker blocking | `standard` | `strict` |
| Third-party storage | `partition` | `block` |
| Fingerprinting protection | `standard` | `strict` |
| Referrer policy | `strict-origin-when-cross-origin` | `same-origin` |
| HTTPS-first | `true` | `true` |
| DNS mode | `system` | `system` |
| Safe browsing | `off` | `off` |
| Telemetry | `off` | `off` |
| Search suggestions | `false` | `false` |
| Crash reports | `off` | `off` |

## Things that are never on by default

- Remote telemetry, crash uploads or session replay.
- A Solance account, Solance sync or a Solance-operated privacy service.
- Remote tracker-list downloads.
- Search suggestions or a preselected remote search provider.
- Remote safe-browsing lookups.
- Third-party extension update sources.
- Speculative DNS, connection or page prefetching.

## Known limits

- Fingerprinting protection is not complete and may break sites.
- Tracker blocking cannot stop first-party or server-side tracking.
- Partitioning reduces cross-site state but does not make a user anonymous.
- HTTPS-first falls back only with a user decision, but an HTTPS site can still
  be malicious.
- Secure deletion, private browsing and DoH have the limits described in
  `docs/privacy/architecture.md`.
