# Theme Template

A minimal copyable theme package. `theme.json` validates against
`data/schemas/theme.schema.json`.

## Create a local theme

1. Copy this directory to a new local directory outside the repository.
2. Change `id` to your own reverse-DNS-style identifier, for example
   `org.example.theme.mine`.
3. Change `name`, `author`, `description` and `license` to accurate values.
4. Edit colours, typography, radii and motion tokens. Omitted tokens inherit
   from the built-in light or dark baseline selected by `appearance.base`.
5. Keep assets relative and inside the package. Do not add scripts, remote URLs,
   absolute paths or `..` path segments.
6. When the theme engine exists, install the directory locally and check the
   preview. Import will validate the manifest, paths, limits and contrast.

No build step is required. The template is declarative data only.

## Files

- `theme.json`: the manifest.

## Status

The manifest schema and template exist. Theme installation and rendering are
planned for M5. See `docs/api/theme-api.md` for tokens, CSS mapping, resolution
order and open limits.
