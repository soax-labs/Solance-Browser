# Validators (`tools/validators/`)

## Purpose

Development-time validation for the architecture layout and its data files. The
scaffold validator is the only executable tool implemented in the layout phase.
It does not test a browser because no browser exists yet.

## Files

| File | Purpose |
| --- | --- |
| `validate_scaffold.py` | Validates required paths, README coverage, JSON, schemas, defaults invariants and relative Markdown links |
| `requirements.txt` | Development-only Python dependency (`jsonschema`) |
| `required_tree.json` | Manifest of directories required by the architecture layout |

## Usage

From the `browser/` project root:

```sh
python -m pip install -r tools/validators/requirements.txt
python tools/validators/validate_scaffold.py
```

Optional explicit root:

```sh
python tools/validators/validate_scaffold.py --root .
```

Exit status is `0` on success, `1` on validation errors and `2` for an invalid
root path.

## What the scaffold validator checks

1. Root files (`CMakeLists.txt`, `README.md`, `LICENSE`, contribution, security,
   conduct and formatting files).
2. Every directory in `required_tree.json` exists.
3. Every non-hidden project directory has a `README.md`, including extra
   directories that are not in the required tree.
4. Required app placeholder files, build helper files, docs and ADRs exist.
5. Root CMake remains a host foundation: it defines the project and Gecko option
   and contains no active Gecko or `libxul` link command.
6. Every JSON file parses and has no duplicate object keys.
7. The three JSON Schemas are valid Draft 2020-12 schemas.
8. Configuration defaults, privacy presets and the theme template validate
   against their schemas.
9. The default privacy values match the shipped `standard` preset and do not
   enable remote services, telemetry, account sync, search suggestions or
   speculative network activity.
10. Relative Markdown links resolve inside the project root. External URLs are
    not fetched.

## Dependencies and boundaries

- Python 3.10+.
- `jsonschema` is required for schema checks and is a development dependency
  only. It must never be added to the browser runtime.
- No network access is needed by the validator.
- The validator does not replace module tests, privacy regression tests, Gecko
  integration tests or a dependency-graph checker. Those are planned separate
  suites; see `docs/development/testing-architecture.md`.

## Status

Implemented: `validate_scaffold.py`. It validates the scaffold and data files,
not browser behaviour.
