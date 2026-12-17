# Theme API

**Status:** design contract for schema version 1. The schema
(`data/schemas/theme.schema.json`) and a template
(`data/templates/theme/theme.json`) exist. No theme engine or loader exists.

## 1. Model

A theme is a declarative package with a `theme.json` manifest and optional local
assets. Themes contain design tokens and licensed assets. They do not contain
JavaScript, native code, remote URLs, custom CSS or anything executable.

The interface consumes tokens through the `interface/design-system`. Components
must use design tokens instead of hard-coded colours, fonts, spacing and motion
values. This lets a theme change the whole interface without a rebuild.

## 2. Package layout

```text
my-theme/
├── theme.json
├── fonts/        (optional, listed in assets.fonts)
├── images/       (optional, listed in assets.images)
└── icons/        (optional, listed in assets.icons)
```

- `theme.json` is validated by `data/schemas/theme.schema.json`.
- `version` is the theme schema version; currently `1`.
- `id` is a lowercase reverse-DNS-style identifier that the author controls.
- Asset paths are relative, use forward slashes, contain no `..` segment and
  must resolve inside the package directory.
- The archive or directory transport for import/export is not finalised.

## 3. Manifest fields

| Field | Required | Meaning |
| --- | --- | --- |
| `version` | Yes | Theme schema version, currently `1` |
| `id` | Yes | Stable theme identifier |
| `name` | Yes | Display name |
| `author` | No | Author or organisation text |
| `description` | No | Short description |
| `license` | No | SPDX identifier or short license text reference |
| `appearance` | Yes | Token groups described below |
| `assets` | No | Lists of relative font, image and icon files |

`appearance` groups:

- `base`: `light` or `dark`. Sets the base colour scheme for controls and
  scrollbars.
- `colours`: named colour tokens.
- `typography`: UI font family, monospace family and base size in pixels.
- `radii`: small, medium and large corner radii in pixels.
- `motion`: duration scale and reduced-motion policy.

## 4. Token to CSS mapping

| Manifest token | CSS custom property | Notes |
| --- | --- | --- |
| `appearance.colours.background` | `--solance-color-background` | Window and page background |
| `appearance.colours.surface` | `--solance-color-surface` | Toolbars, cards, panels |
| `appearance.colours.text` | `--solance-color-text` | Primary text |
| `appearance.colours.text_muted` | `--solance-color-text-muted` | Secondary text |
| `appearance.colours.accent` | `--solance-color-accent` | Selection, focus and primary action |
| `appearance.colours.accent_text` | `--solance-color-accent-text` | Text on accent |
| `appearance.colours.border` | `--solance-color-border` | Dividers and outlines |
| `appearance.colours.danger` | `--solance-color-danger` | Destructive and error states |
| `appearance.colours.warning` | `--solance-color-warning` | Warning states |
| `appearance.colours.success` | `--solance-color-success` | Success states |
| `appearance.typography.font_family` | `--solance-font-ui` | UI font stack |
| `appearance.typography.monospace_family` | `--solance-font-mono` | Monospace stack |
| `appearance.typography.base_size_px` | `--solance-font-size-base` | Root size in pixels |
| `appearance.radii.small` | `--solance-radius-small` | Small controls |
| `appearance.radii.medium` | `--solance-radius-medium` | Panels and inputs |
| `appearance.radii.large` | `--solance-radius-large` | Large surfaces |
| `appearance.motion.duration_scale` | `--solance-motion-scale` | Multiplier for motion duration |

Missing tokens inherit from the built-in light or dark baseline selected by
`appearance.base`. A theme must not rely on a token that is absent from its
manifest unless it is documented as optional.

Accessibility constraints have priority: operating-system forced-colours and
reduced-motion preferences are honoured even when a theme sets different
values. Text contrast checks are part of token validation; a theme with
insufficient contrast is rejected or clearly flagged with an accessible
fallback.

## 5. Assets and limits

- Allowed asset types are fonts, raster images and icons with verified licenses.
- SVG is treated as untrusted markup and will need sanitisation before use;
  SVG support may be excluded from the first version.
- Remote assets and URLs are forbidden. Themes work offline.
- Font licenses must be included with the package or reference an installed
  system font.
- Size limits, image dimension limits and maximum asset counts must be defined
  before implementation; the schema currently bounds string lengths and sizes
  through validation code to be written.

## 6. Resolution order

From lowest to highest priority:

1. Built-in design-system baseline for light/dark.
2. Active theme package tokens.
3. User overrides stored in configuration or the customisation editor.
4. Accessibility requirements from the platform or user settings.

The active theme is selected by `appearance.theme` in configuration:
`system`, a built-in theme, or an installed theme ID. A missing or invalid theme
falls back to `system` with a local diagnostic. It never downloads a replacement.

## 7. Create, import, export, share and remove

- **Create:** copy `data/templates/theme/`, change `id` and tokens, then install
  locally. No build step is required.
- **Import:** accept a local directory or supported archive only after the user
  chooses it. Validate the manifest, path containment, asset types, license
  metadata, size limits and contrast. Never execute package content.
- **Export:** copy the validated package to a user-chosen location. Export does
  not upload anything.
- **Share:** the user shares the exported package or its identifier through
  their own channel. Solance does not require a theme gallery or account.
- **Remove:** delete the installed package and its managed assets. If it was
  active, switch to `system`. User overrides that referenced the theme remain
  but are inactive.

## 8. Conceptual theme-engine interface

The following names are provisional and not implemented:

```text
validatePackage(path) -> validation report
installPackage(path) -> installed theme id
removePackage(themeId) -> result
listThemes() -> installed + built-in metadata
setActiveTheme(themeId | "system") -> result
resolveTokens(themeId, base, userOverrides, accessibility) -> resolved tokens
exportPackage(themeId, destination) -> result
subscribe(themeChanged) -> token change notification
```

The engine never exposes files or privileged APIs to the theme. The interface
receives resolved token data only.

## 9. Versioning

- `version` changes when the manifest schema breaks compatibility.
- Older theme versions are migrated in memory where possible; a migration never
  guesses missing colours or alters assets.
- Themes should remain usable across browser updates. If a token is removed, the
  engine maps it to a documented replacement and warns the theme author.

## 10. Open issues

- Archive format and file extension for shareable packages.
- Contrast thresholds and automated validation rules.
- SVG sanitisation policy and allowed image formats.
- Limits on asset size and package count.
- Whether a future theme may supply custom CSS. The current answer is no.
