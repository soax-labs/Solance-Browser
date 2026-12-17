# Customisation (`customisation/`)

Lets users change appearance, layout, shortcuts, gestures, styles, scripts and workspaces without rebuilding the browser.

## Responsibilities

Theme loading and resolution, appearance, layout, typography, colour, icons, animation, keyboard shortcuts, mouse gestures, user styles, user scripts, workspaces, toolbars, context menus and the configuration editor.

## Modules

| Module | Purpose |
| --- | --- |
| [`theme-engine/`](theme-engine/README.md) | Validates, resolves and applies declarative theme packages using the Theme API. Falls back safely on invalid themes. |
| [`appearance/`](appearance/README.md) | Resolved appearance values for windows, toolbars, surfaces and built-in themes. |
| [`layout-engine/`](layout-engine/README.md) | Declarative layout regions and placement rules for browser chrome and workspaces. |
| [`typography/`](typography/README.md) | Font stacks, base size, text scaling and font asset handling. |
| [`colour-system/`](colour-system/README.md) | Colour roles, light/dark/system resolution and contrast checks. |
| [`icon-system/`](icon-system/README.md) | Built-in and packaged icon sets, size rules and missing-icon fallbacks. No remote icon fetch. |
| [`animation/`](animation/README.md) | Motion tokens, duration scaling and reduced-motion requirements. |
| [`keyboard-shortcuts/`](keyboard-shortcuts/README.md) | Shortcut map, command binding, conflict detection, import, export and reset. |
| [`gestures/`](gestures/README.md) | Mouse gesture bindings and command mapping. Gestures are off until the user configures them. |
| [`user-styles/`](user-styles/README.md) | Optional sandboxed CSS scoped to sites or supported chrome surfaces. |
| [`user-scripts/`](user-scripts/README.md) | Optional constrained user scripts with separate warning, permission and sandbox design. Disabled by default. |
| [`workspaces/`](workspaces/README.md) | Named groups of windows, tabs, layout and workspace settings with export rules. |
| [`toolbar-customisation/`](toolbar-customisation/README.md) | Toolbar item registry, placement, overflow and reset to default. |
| [`context-menus/`](context-menus/README.md) | Menu item registry and user overrides for browser context menus. |
| [`configuration-editor/`](configuration-editor/README.md) | Graphical editor for validated configuration, shortcuts and layout with reset and export controls. |

## Boundaries and dependencies

Depends on `core` and the `ownership` package-storage port. Themes are declarative and executable customisation needs a separate sandbox. The interface consumes resolved tokens; customisation must not depend on engine internals.

## Status

Planned or scaffold only in the layout phase. No runtime implementation exists. See [`docs/architecture/dependency-map.md`](../docs/architecture/dependency-map.md) and the root [`README.md`](../README.md).
