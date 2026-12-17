# Customisation Architecture

**Status:** design baseline. No customisation runtime exists. Theme and
configuration schemas are scaffolded.

## 1. User-controlled experience

Users can change the browser without rebuilding it:

- themes, window appearance, fonts, colours and animations;
- toolbar placement, navigation layout, tab appearance and tab behaviour;
- sidebar configuration and workspace layout;
- context menus, keyboard shortcuts and mouse gestures;
- search providers, start pages and new-tab pages;
- user styles and user scripts;
- extension behaviour through extension permissions and settings.

The browser owns safe extension points. Customisation can only affect those
points; it cannot inject privileged code or change security controls.

## 2. Subsystem map

| Module | Responsibility |
| --- | --- |
| `customisation/theme-engine` | Load, validate, resolve and apply theme packages through the Theme API |
| `customisation/appearance` | Resolved window, toolbar and surface appearance values |
| `customisation/layout-engine` | Declarative layout regions and placement rules for browser chrome |
| `customisation/typography` | Font stacks, sizes and text scaling defaults |
| `customisation/colour-system` | Colour roles, contrast checks and light/dark/system resolution |
| `customisation/icon-system` | Icon set selection and sizing from bundled or packaged icons |
| `customisation/animation` | Motion tokens, duration scaling and reduced-motion handling |
| `customisation/keyboard-shortcuts` | Shortcut map, conflict detection, import and reset |
| `customisation/gestures` | Mouse gesture bindings, disabled by default until configured |
| `customisation/user-styles` | Optional sandboxed CSS applied to user-selected scopes |
| `customisation/user-scripts` | Optional constrained scripts; disabled unless enabled by the user |
| `customisation/workspaces` | Named groups of windows, tabs, layout and workspace settings |
| `customisation/toolbar-customisation` | Toolbar item model, placement and overflow rules |
| `customisation/context-menus` | Menu item registry and user overrides |
| `customisation/configuration-editor` | Graphical editor for configuration, shortcuts and layout |

## 3. Extension points and data model

Customisation is built from three data types:

1. **Design tokens:** named values for colour, typography, spacing, radius and
   motion. Components consume tokens through CSS custom properties.
2. **Layout and binding data:** declarative placement for toolbars, tabs,
   sidebar, menus, shortcuts and gestures. Each item references a registered
   component or command ID; a package cannot declare new privileged commands.
3. **Scoped assets:** fonts, images and icons with verified licenses. No
   executable content in a theme.

Any UI surface that should be customisable must be described in a registry with
a stable ID, accepted properties and fallback behaviour. An unknown ID or
removed surface falls back safely, and the customisation is reported as
partially incompatible.

## 4. Resolution order

For appearance and layout values, from lowest to highest priority:

1. Built-in design-system and layout defaults.
2. Active theme package.
3. Workspace or profile layout settings.
4. Explicit user overrides.
5. Accessibility requirements (forced colours, reduced motion, text scaling).

A setting that is locked by policy cannot be overridden. If a theme or layout
references a missing component, the default component is used and a diagnostic
is shown. Resolution never reaches the network.

## 5. Packages and portability

Customisation packages can be created, imported, exported, shared and removed
without a build step. The theme manifest is defined at schema version 1. Other
package types (layout, shortcut set, icon set) need their own versioned
manifests before implementation. A package contains:

- a versioned manifest with an ID, name, author and license;
- declarative values or assets only;
- no absolute paths, remote URLs or executable files;
- a clear compatibility declaration for browser and schema versions.

Import validates and previews before applying. Export writes a complete
package. Sharing is user-controlled; there is no mandatory gallery, account or
remote catalog. Removal restores defaults or the next active package. If an
import is only partly supported, unsupported items are skipped and listed.

## 6. User styles and user scripts

- **User styles:** CSS scoped by the user to sites or browser chrome surfaces.
  They cannot read page data or call privileged APIs. Chrome-scope styles use
  supported custom properties and selectors only, not arbitrary chrome DOM or
  internal element IDs.
- **User scripts:** optional scripts that run in a constrained sandbox, by
  default against web content, with explicit site matches. They do not receive
  chrome privileges. Installing or enabling one requires a clear warning and a
  permission review. Scripts are disabled by default and their upstream-like
  execution details need a separate security design.
- Scripts and styles are stored separately from themes. A theme cannot enable
  them.

## 7. New-tab pages, start pages and search providers

- Start and new-tab pages can be built-in, set to a user URL or supplied as a
  package. Packaged pages run as untrusted content in an isolated context, with
  no chrome privileges. They get data only through explicit, typed APIs.
- Search providers are configured by the user. Custom providers need a name,
  search URL template and documented data handling. No remote provider is
  selected by default.
- Provider changes and new-tab changes never alter privacy defaults silently.

## 8. Workspaces

A workspace groups tabs, windows, layout and optionally settings. Workspaces are
stored in the profile, can be exported when session export is selected and never
include private-window data. Security- and privacy-critical keys cannot be
weakened by workspace scope. See the configuration API for scope limits.

## 9. Compatibility and recovery

- Every customisation file is versioned and validated against a schema.
- Unknown newer versions are refused, not partially applied.
- A broken package cannot prevent startup. The interface falls back to built-in
  defaults and shows a local error.
- Removing a package restores the previous valid state.
- Updates do not silently rewrite user packages. Migration produces a report and
  keeps a backup until the user accepts the migrated package.

## 10. Open issues

- Layout package schema and supported surfaces.
- Shortcut and gesture package schema.
- Exact sandbox and permission model for user scripts.
- Limits for assets, packages and chrome-scope user styles.
- Archive format for shareable packages.
- How themes and extensions interact when both want to change toolbar items.
