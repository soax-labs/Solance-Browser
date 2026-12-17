# Architecture Documentation

This directory holds the system design baseline. All documents describe planned
functionality unless a section explicitly says otherwise.

| Document | Contents |
| --- | --- |
| [`directory-tree.md`](directory-tree.md) | Complete generated directory map with non-README files |
| [`overview.md`](overview.md) | Principles, layers, process model, runtime flows and failure rules |
| [`gecko-integration.md`](gecko-integration.md) | The Gecko source-overlay approach, existing surfaces, upstream changes and limits |
| [`dependency-map.md`](dependency-map.md) | Allowed dependencies, domain facades and the integration map |
| [`module-catalog.md`](module-catalog.md) | Every module, its purpose and its dependencies |
| [`data-boundaries.md`](data-boundaries.md) | Ownership boundaries between application, cache, temporary and user data |
| [`security-model.md`](security-model.md) | Trust boundaries, assets, attacker classes and non-goals |

Related documents:

- [ADRs](../decisions/README.md)
- [Roadmap](../development/roadmap.md)
- [Open decisions](../development/unresolved-decisions.md)
- [Testing architecture](../development/testing-architecture.md)
