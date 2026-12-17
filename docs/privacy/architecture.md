# Privacy Architecture

**Status:** design baseline. No privacy enforcement is implemented yet.

## 1. Principles

1. **User control:** every privacy-relevant behaviour is documented and
   configurable unless it is required for basic security or web compatibility.
2. **Documented defaults:** defaults live in versioned data files and this
   documentation. Changing one requires an ADR and regression tests.
3. **No hidden network activity:** no telemetry, remote lookup, remote list or
   account service is enabled silently. See the inventory in section 5.
4. **Fail closed:** a policy evaluation error must not silently disable a
   protection. Privacy-critical keys fall back to documented defaults.
5. **Honest limits:** blocking, partitioning and fingerprinting controls reduce
   exposure. They do not make a user anonymous.
6. **Local-first diagnostics:** privacy events and statistics stay local unless
   the user explicitly exports them.

## 2. Subsystems

| Subsystem | Owns | Depends on |
| --- | --- | --- |
| `privacy/privacy-manager` | Public facade, effective privacy policy, coordination of presets and site rules | `core/configuration`, other privacy modules |
| `privacy/tracker-protection` | Tracker-category policy, list metadata, allow/block decisions | manager, Gecko enforcement port |
| `privacy/cookie-management` | First-party and third-party cookie policy, session policy, clear-on-exit categories | manager, storage-port contract |
| `privacy/third-party-storage` | Partitioning expectations and tests for third-party storage isolation | manager, Gecko enforcement port |
| `privacy/fingerprinting-protection` | Fingerprinting mode, documented normalization scope, compatibility overrides | manager, tests |
| `privacy/permission-management` | Default permission policy, third-party prompt blocking, revocation rules | manager, `engine/gecko/permissions` adapter |
| `privacy/referrer-control` | Referrer policy selection and per-site overrides | manager |
| `privacy/network-protection` | Speculative connection, prefetch and HTTPS-first policy | manager, networking port |
| `privacy/dns` | Resolver choice model, DoH disclosure, no default resolver | manager, networking port |
| `privacy/secure-browsing` | Opt-in reputation-check policy and provider disclosure | manager, external-services boundary |
| `privacy/telemetry-control` | Telemetry mode enforcement, endpoint allow-list, audit hooks | manager, diagnostics |
| `privacy/privacy-presets` | Shipped standard, strict and custom preset semantics | manager, configuration |
| `privacy/privacy-dashboard` | Local-only view of policy decisions and site data | manager, ownership inventory |
| `privacy/site-isolation` | Expectations and tests for Gecko site-isolation behaviour | manager, engine |
| `privacy/policies` | Privacy rule data, policy locks, list provenance metadata | manager, `data/policies` |

## 3. Decision flow

Privacy decisions are made in the parent process by domain services and applied
at the Gecko boundary:

1. The effective configuration is resolved for the profile, workspace and site.
2. The privacy manager turns the preset, custom settings and site overrides into
   a policy decision for the request type: document, subresource, cookie access,
   storage access, permission prompt, navigation upgrade or DNS choice.
3. `engine/gecko/integration` applies the decision through an existing Gecko
   control where one exists. If no control exists, the gap is recorded as an
   upstream integration task in `gecko-integration.md`.
4. A decision may emit a local event with category and origin for the privacy
   dashboard. Events must not contain page content, search terms or credentials.
5. If a decision cannot be computed, the stricter documented default applies and
   the failure is logged locally. The browser must not continue with a weaker
   policy silently.

Site overrides cannot override a policy lock. Per-site settings use the same
configuration schema as global settings and are limited to scoped keys
documented in the configuration API.

## 4. Presets and customisation

- **Standard (default):** balanced baseline. Blocks known trackers, isolates
  third-party storage, applies standard fingerprinting reduction, asks for
  permissions and uses a conservative referrer policy.
- **Strict:** blocks more third-party storage and uses stronger fingerprinting
  and referrer settings. Higher site breakage is expected.
- **Custom:** user-controlled values. Editing a preset-controlled field in the
  UI changes the preset to custom.

Exact mechanisms for each tracker or fingerprinting mode must be documented as
they are implemented. The schema names describe policy intent, not a guarantee
that every mechanism exists in the current Gecko revision.

## 5. Network activity inventory

| Activity | Default | Trigger | Data leaving the device | Status |
| --- | --- | --- | --- | --- |
| Web navigation and subresources | On | User opens a page | Normal web requests (IP, TLS, HTTP metadata) | Gecko behaviour; unavoidable for browsing |
| System DNS resolution | On | Any network request | Resolver queries to the OS-configured resolver | Gecko/OS behaviour |
| DNS-over-HTTPS | Off | User selects a resolver | DNS queries to the chosen resolver | Planned |
| Tracker-list updates | Off | User opts in | List fetch metadata | Planned; bundled lists by default |
| Safe-browsing remote checks | Off | User opts in later | URLs or hashes to the chosen provider, per provider design | Planned opt-in only |
| Search suggestions | Off | User enables suggestions | Typed characters to the search provider | Planned opt-in only |
| Search queries | Only on submit to a user-chosen provider | User submits a search | Query to the provider | Planned; no default remote provider |
| Telemetry | Off | Never by default | None | Planned; remote mode requires explicit consent |
| Crash report submission | Off | User reviews and submits | Crash data chosen by the user | Planned opt-in only |
| Sync | Off | User configures a provider | Selected data classes, encrypted per the future sync design | Planned |
| Extension updates/third-party sources | Off | User enables a source | Update requests to that source | Planned opt-in only |
| Product updates | Not implemented | Not defined yet | TBD; must be documented and controllable | Open decision |
| Certificate validation/revocation | Part of TLS | HTTPS connection | TLS and optional revocation traffic | Must be audited in M1 |
| Speculative connections, DNS prefetch, link prefetch | Off | Never by default | Reduces opportunistic requests | Planned |

No feature may add a new row or change a default without updating this table,
the defaults file and tests.

## 6. Private browsing

Private windows use Gecko's non-persistent browsing session. Solance must not
copy private history, cookies, cache or form data into persistent profile data
or export it. Private browsing does not hide traffic from the network, DNS,
employer, operating system or a compromised device, and downloads or files the
user explicitly saves can remain on disk.

## 7. Clear browsing data

Clearing supports categories: cache, cookies and site data, history, downloads
records, form data and sessions. The user selects scope (time range, sites or
all) and sees which categories affect signed-in sessions. Deletion mechanics
belong to `ownership/deletion`; privacy defines categories and default
behaviour. "Clear data" must not silently delete bookmarks, passwords,
extensions, themes or configuration.

## 8. Policies and enterprise controls

Policy files can supply defaults and lock keys. Locks are evaluated after user
layers and cannot be silently overridden. Policy conflicts are rejected with a
diagnostic instead of a guessed winner. Privacy policy data must document its
source and version. Remote policy fetch is not part of the baseline.

## 9. Verification and limits

Privacy regression tests under `tests/privacy/` must verify defaults,
config-precedence effects, no unexpected default endpoints, site overrides,
clear-data categories and private-window isolation. Tests must be run against
the pinned Gecko revision because actual enforcement depends on Gecko.

The project must not promise:

- anonymity from network observers, websites or the operating system;
- complete tracker blocking (first-party and server-side tracking remain);
- complete fingerprinting resistance;
- that "Do Not Track" or similar signals are respected by websites;
- that a VPN, proxy or DoH resolver is trustworthy.
