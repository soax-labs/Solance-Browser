# Privacy Documentation

| Document | Contents |
| --- | --- |
| [`architecture.md`](architecture.md) | Privacy subsystems, enforcement flow, remote-activity rules |
| [`defaults.md`](defaults.md) | Documented defaults for every privacy-relevant control |

The normative default values are stored in
`data/defaults/configuration.json` and `data/defaults/privacy-presets.json`.
When a table here disagrees with those files, the schema/defaults change must
include a documentation fix before merge.

Private browsing, tracker protection and fingerprinting control have limits. The
project does not promise absolute anonymity or complete fingerprinting
resistance.
