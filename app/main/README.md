# Main Application Entry (`app/main/`)

## Purpose

Owns the process entry point and the top-level application object. It turns
process arguments into an `ApplicationContext`, invokes bootstrap, starts the
application lifecycle and performs ordered shutdown.

## Planned files

| File | Planned responsibility | Current state |
| --- | --- | --- |
| `main.cpp` | Process entry; parse arguments; create context; call bootstrap | Comment-only placeholder; not compiled |
| `application.hpp` | Application lifecycle facade used by the other files | Include guard and status note; no types declared |
| `application.cpp` | Application object and lifecycle delegation | Comment-only placeholder; not compiled |
| `application_context.hpp` | Process-level context passed through startup | Include guard and status note; no types declared |
| `startup.cpp` | Ordered startup sequence through bootstrap and lifecycle | Comment-only placeholder; not compiled |
| `shutdown.cpp` | Ordered shutdown, data flush, lock release and failure report | Comment-only placeholder; not compiled |

The files contain no fake implementation and are not part of any build target in
the layout phase. They become real code in M1/M2.

## Dependencies

- `app/bootstrap` for startup checks and initialization order.
- `app/lifecycle` for lifecycle orchestration.
- `core` for the composition contracts.

It must not contain privacy policy, extension permissions or direct Gecko calls.

## Boundaries

Startup must not require network access or an account. Gecko startup remains
behind `engine/gecko/`.

## Status

Scaffold only. See `docs/development/roadmap.md` and
`docs/architecture/overview.md`.
