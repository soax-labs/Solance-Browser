# Browser Services (`services/`)

Implements optional browser capabilities that sit above engine adapters and privacy policy.

## Responsibilities

Search, translation, autofill, password management, bookmarks, downloads, reading mode, notifications, clipboard, accessibility services, spellcheck, media and web apps.

## Modules

| Module | Purpose |
| --- | --- |
| [`search/`](search/README.md) | Search provider selection, query dispatch and provider privacy metadata. No preselected remote provider. |
| [`translation/`](translation/README.md) | Optional local or remote translation capability with explicit provider disclosure. |
| [`autofill/`](autofill/README.md) | Form and address autofill data, matching and user control. Sensitive fields require explicit rules. |
| [`password-manager/`](password-manager/README.md) | Local credential storage integration, capture, fill rules and optional external manager boundary. |
| [`bookmarks/`](bookmarks/README.md) | Bookmark model, folders, queries, import/export integration and validation. |
| [`downloads/`](downloads/README.md) | Download records, destination policy, history and clear/export rules. |
| [`reading-mode/`](reading-mode/README.md) | Reader-mode eligibility, extraction presentation and local reading preferences. |
| [`notifications/`](notifications/README.md) | Browser notification service and permission checks. No remote notification push service by default. |
| [`clipboard/`](clipboard/README.md) | Clipboard read/write policy, permission checks and sensitive-data handling. |
| [`accessibility/`](accessibility/README.md) | Backend accessibility services and platform accessibility integration beyond UI components. |
| [`spellcheck/`](spellcheck/README.md) | Spellcheck dictionaries, language selection and optional dictionary download policy. |
| [`media/`](media/README.md) | Media controls, codec capability reporting and autoplay policy. Playback uses Gecko. |
| [`web-apps/`](web-apps/README.md) | Optional installable-site and web-app metadata. Disabled unless the user installs a site. |

## Boundaries and dependencies

Depends on `core`, `privacy`, `security` and `ownership` facades. Remote providers are optional, off unless enabled and disclosed. Services never call Gecko directly.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
