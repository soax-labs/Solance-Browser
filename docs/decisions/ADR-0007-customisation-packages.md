# ADR-0007: Declarative Customisation Packages Without Rebuilds

- Status: Accepted
- Date: 2026-12-16

## Context

Freedom requires users to change themes, layout, toolbar placement, fonts,
colours, animations, shortcuts, context menus and other interface details
without rebuilding the browser. Executable customisation would create a large
security hole. A shared format is needed for creating, importing, exporting,
sharing and removing packages.

## Decision

- Themes and most customisation packages are declarative data: JSON manifests,
  tokens, CSS and licensed assets. They contain no executable code.
- A theme package contains a `theme.json` validated by
  `data/schemas/theme.schema.json` plus relative assets. It cannot contain
  scripts, native code or paths that escape the package directory.
- Design tokens map to documented CSS custom properties. The theme engine
  resolves tokens into the interface's design system. Interface components must
  consume tokens, not hard-coded colours or fonts.
- Users can create a package by copying the template under
  `data/templates/theme/`, editing it and installing the local directory or
  archive. No build step is required.
- Import, export, share and remove operate on a package as a unit. Import
  validates the manifest, limits and asset types. Removal deletes the package
  and resets anything that depended on it to a safe default.
- User styles and user scripts follow separate, more restrictive paths. Styles
  are sandboxed CSS. Scripts are optional, disabled by default and run in a
  constrained context; they are never treated as theme data.
- Browser layout capabilities are limited by documented extension points. A
  package cannot add arbitrary privileged code or change security controls.

## Alternatives considered

- **Arbitrary chrome CSS/JS like old userChrome modifications:** powerful but
  fragile and dangerous; not the default API.
- **Recompile themes into the browser:** violates "no rebuild" and blocks
  sharing.
- **Only built-in settings with no packages:** fails sharing and portability.

## Consequences

- Interface components and layout must be designed for customisability from
  the start.
- The theme API needs versioning and migration just like configuration.
- Scripts, if implemented, need their own permission and sandbox design.

## Follow-up

Publish the theme API, package size and asset limits, and token-to-CSS mapping
in M5. User script sandboxing needs a separate security design.
