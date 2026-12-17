# Documentation

This directory contains the Solance architecture and design baseline. All
browser functionality is **planned** unless a document says otherwise. The only
implemented tooling is the layout validator.

| Area | Start here | Contents |
| --- | --- | --- |
| Architecture | [`architecture/README.md`](architecture/README.md) | System overview, Gecko integration, dependency map, module catalog, data boundaries and security model |
| Development | [`development/README.md`](development/README.md) | Build system, testing architecture, roadmap and open decisions |
| Privacy | [`privacy/README.md`](privacy/README.md) | Privacy architecture and documented defaults |
| Security | [`security/README.md`](security/README.md) | Security architecture and threat model |
| Ownership | [`ownership/README.md`](ownership/README.md) | Local-first data, export/import, backup, encryption, sync and deletion |
| Customisation | [`customisation/README.md`](customisation/README.md) | Themes, layout, shortcuts, styles and scripts |
| Extensions | [`extensions/README.md`](extensions/README.md) | Extension lifecycle, permissions, compatibility and developer guide |
| APIs | [`api/README.md`](api/README.md) | Theme and configuration API contracts |
| Decisions | [`decisions/README.md`](decisions/README.md) | Architecture Decision Records |
| User guides | [`user-guides/README.md`](user-guides/README.md) | Planned end-user documentation |
| Troubleshooting | [`troubleshooting/README.md`](troubleshooting/README.md) | Planned recovery and troubleshooting guides |

## Reading order for new contributors

1. Root [`README.md`](../README.md) for the project status.
2. [`architecture/overview.md`](architecture/overview.md) for principles and layers.
3. [`architecture/gecko-integration.md`](architecture/gecko-integration.md) for the
   central technical constraint.
4. [`architecture/dependency-map.md`](architecture/dependency-map.md) for allowed
   dependencies.
5. The README of the subsystem you will work in.
6. [`development/unresolved-decisions.md`](development/unresolved-decisions.md)
   before assuming any interface or mechanism is final.
