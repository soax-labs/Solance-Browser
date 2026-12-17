# Security Documentation

| Document | Contents |
| --- | --- |
| [`architecture.md`](architecture.md) | Security subsystem responsibilities, boundaries and controls |
| [`threat-model.md`](threat-model.md) | Assets, actors, abuse cases and non-goals |

Security work reuses Gecko's sandbox, process isolation, TLS and cryptographic
infrastructure. Solance must not weaken those controls. The layout phase makes
no security claim for unimplemented code.
