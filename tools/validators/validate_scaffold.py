#!/usr/bin/env python3
"""Validate the Solance architecture layout and scaffold data.

This checks structure, documentation coverage, JSON files, JSON Schemas,
schema/default consistency and relative Markdown links. It does not test a
browser, because no browser implementation exists in the layout phase.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

REQUIRED_ROOT_FILES = [
    "CMakeLists.txt",
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    ".gitignore",
    ".editorconfig",
    ".clang-format",
    ".clang-tidy",
]

REQUIRED_APP_MAIN_FILES = [
    "app/main/main.cpp",
    "app/main/application.cpp",
    "app/main/application.hpp",
    "app/main/startup.cpp",
    "app/main/shutdown.cpp",
    "app/main/application_context.hpp",
]

REQUIRED_BUILD_FILES = [
    "build/cmake/SolanceOptions.cmake",
    "build/cmake/SolanceGecko.cmake",
    "build/cmake/SolanceTests.cmake",
    "build/cmake/README.md",
]

REQUIRED_DOCS = [
    "docs/README.md",
    "docs/architecture/README.md",
    "docs/architecture/overview.md",
    "docs/architecture/gecko-integration.md",
    "docs/architecture/dependency-map.md",
    "docs/architecture/module-catalog.md",
    "docs/architecture/directory-tree.md",
    "docs/architecture/data-boundaries.md",
    "docs/architecture/security-model.md",
    "docs/development/README.md",
    "docs/development/build-system.md",
    "docs/development/testing-architecture.md",
    "docs/development/roadmap.md",
    "docs/development/unresolved-decisions.md",
    "docs/privacy/README.md",
    "docs/privacy/architecture.md",
    "docs/privacy/defaults.md",
    "docs/ownership/README.md",
    "docs/ownership/architecture.md",
    "docs/ownership/formats.md",
    "docs/security/README.md",
    "docs/security/architecture.md",
    "docs/security/threat-model.md",
    "docs/customisation/README.md",
    "docs/customisation/architecture.md",
    "docs/extensions/README.md",
    "docs/extensions/architecture.md",
    "docs/extensions/developer-guide.md",
    "docs/extensions/compatibility.md",
    "docs/api/README.md",
    "docs/api/configuration-api.md",
    "docs/api/theme-api.md",
    "docs/decisions/README.md",
    "docs/user-guides/README.md",
    "docs/troubleshooting/README.md",
    "tools/code-generation/README.md",
    "tools/validators/README.md",
    "tools/validators/requirements.txt",
    "tools/validators/required_tree.json",
]

REQUIRED_ADRS = [
    "ADR-0001-gecko-overlay.md",
    "ADR-0002-build-split.md",
    "ADR-0003-configuration-format.md",
    "ADR-0004-local-first-sync.md",
    "ADR-0005-extension-architecture.md",
    "ADR-0006-privacy-defaults.md",
    "ADR-0007-customisation-packages.md",
    "ADR-0008-license.md",
]

SKIP_DIR_NAMES = {".git", ".github", "out", "node_modules", "__pycache__", ".venv"}
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.counts = {
            "required_directories": 0,
            "readmes": 0,
            "json_files": 0,
            "schemas": 0,
            "schema_validated_files": 0,
            "links_checked": 0,
        }

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)


def rel(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return str(path)


def no_duplicate_object_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key!r}")
        result[key] = value
    return result


def check_required_paths(root: Path, report: Report) -> None:
    for name in REQUIRED_ROOT_FILES:
        if not (root / name).is_file():
            report.error(f"missing root file: {name}")

    required_tree_path = root / "tools" / "validators" / "required_tree.json"
    if not required_tree_path.is_file():
        report.error("missing tools/validators/required_tree.json")
        return
    try:
        tree = json.loads(required_tree_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        report.error(f"tools/validators/required_tree.json is invalid JSON: {exc}")
        return
    directories = tree.get("directories")
    if not isinstance(directories, list) or not all(isinstance(d, str) for d in directories):
        report.error("required_tree.json: 'directories' must be a list of strings")
        return

    report.counts["required_directories"] = len(directories)
    for directory in directories:
        if not (root / directory).is_dir():
            report.error(f"missing required directory: {directory}/")

    for name in REQUIRED_APP_MAIN_FILES + REQUIRED_BUILD_FILES + REQUIRED_DOCS:
        if not (root / name).is_file():
            report.error(f"missing required file: {name}")

    for name in REQUIRED_ADRS:
        if not (root / "docs" / "decisions" / name).is_file():
            report.error(f"missing required ADR: docs/decisions/{name}")


def check_readmes(root: Path, report: Report) -> None:
    for directory in sorted([root, *[p for p in root.rglob("*") if p.is_dir()]]):
        if directory != root and directory.name in SKIP_DIR_NAMES:
            continue
        if any(part in SKIP_DIR_NAMES for part in directory.relative_to(root).parts):
            continue
        readme = directory / "README.md"
        if readme.is_file():
            report.counts["readmes"] += 1
        else:
            report.error(f"directory has no README.md: {rel(directory, root)}/")


def check_cmake_files(root: Path, report: Report) -> None:
    root_cmake = (root / "CMakeLists.txt").read_text(encoding="utf-8")
    active_cmake = "\n".join(
        line for line in root_cmake.splitlines() if not line.lstrip().startswith("#")
    )
    if "project(Solance" not in active_cmake:
        report.error("CMakeLists.txt does not define the Solance project")
    if "LANGUAGES NONE" not in active_cmake:
        report.error("CMakeLists.txt must not require a compiler before host targets exist")
    if "check_language(CXX)" not in active_cmake or "enable_language(CXX)" not in active_cmake:
        report.error("CMakeLists.txt must discover CXX optionally for future host targets")
    if "target_link_libraries" in active_cmake or "libxul" in active_cmake:
        report.error("CMakeLists.txt must not link Gecko or libxul in the layout phase")
    if "SOLANCE_ENABLE_GECKO" not in active_cmake:
        report.error("CMakeLists.txt does not expose SOLANCE_ENABLE_GECKO")
    for name in REQUIRED_BUILD_FILES:
        if name.endswith(".cmake"):
            text = (root / name).read_text(encoding="utf-8")
            if "include_guard(GLOBAL)" not in text:
                report.error(f"{name}: missing include_guard(GLOBAL)")


def load_json(path: Path, report: Report) -> Any | None:
    try:
        text = path.read_text(encoding="utf-8")
        return json.loads(text, object_pairs_hook=no_duplicate_object_pairs)
    except (json.JSONDecodeError, ValueError, UnicodeDecodeError) as exc:
        report.error(f"{rel(path, report_root)}: invalid JSON: {exc}")
        return None


report_root = Path(".")


def check_json_and_schemas(root: Path, report: Report) -> None:
    global report_root
    report_root = root
    json_files = sorted(
        p for p in root.rglob("*.json")
        if not any(part in SKIP_DIR_NAMES for part in p.relative_to(root).parts)
    )
    parsed: dict[Path, Any] = {}
    for path in json_files:
        report.counts["json_files"] += 1
        data = load_json(path, report)
        if data is not None:
            parsed[path] = data

    try:
        import jsonschema
        from jsonschema import Draft202012Validator, FormatChecker
    except ImportError:
        report.error(
            "Python package 'jsonschema' is required; install with "
            "'python -m pip install -r tools/validators/requirements.txt'"
        )
        return

    schemas: dict[Path, Any] = {}
    for name in ["configuration.schema.json", "privacy-preset.schema.json", "theme.schema.json"]:
        path = root / "data" / "schemas" / name
        if path not in parsed:
            report.error(f"missing or unreadable schema: data/schemas/{name}")
            continue
        report.counts["schemas"] += 1
        try:
            Draft202012Validator.check_schema(parsed[path])
        except Exception as exc:  # jsonschema raises SchemaError
            report.error(f"invalid JSON Schema data/schemas/{name}: {exc}")
            continue
        schemas[path] = parsed[path]

    pairs = [
        ("data/defaults/configuration.json", "data/schemas/configuration.schema.json"),
        ("data/defaults/privacy-presets.json", "data/schemas/privacy-preset.schema.json"),
        ("data/templates/theme/theme.json", "data/schemas/theme.schema.json"),
    ]
    for instance_name, schema_name in pairs:
        instance_path = root / instance_name
        schema_path = root / schema_name
        if instance_path not in parsed or schema_path not in schemas:
            report.error(f"cannot validate {instance_name}: file or schema missing")
            continue
        validator = Draft202012Validator(schemas[schema_path], format_checker=FormatChecker())
        errors = sorted(validator.iter_errors(parsed[instance_path]), key=lambda e: list(e.path))
        for error in errors:
            location = "/".join(str(part) for part in error.path) or "<root>"
            report.error(f"{instance_name} [{location}]: {error.message}")
        if not errors:
            report.counts["schema_validated_files"] += 1

    check_privacy_defaults(root, parsed, report)


def check_privacy_defaults(root: Path, parsed: dict[Path, Any], report: Report) -> None:
    defaults_path = root / "data" / "defaults" / "configuration.json"
    presets_path = root / "data" / "defaults" / "privacy-presets.json"
    if defaults_path not in parsed or presets_path not in parsed:
        return
    defaults = parsed[defaults_path]
    presets = parsed[presets_path]
    privacy = defaults.get("privacy", {})
    preset_name = privacy.get("preset")
    if preset_name not in ("standard", "strict"):
        report.error("data/defaults/configuration.json: privacy.preset must be 'standard' or 'strict'")
        return
    preset = presets.get("presets", {}).get(preset_name)
    if not isinstance(preset, dict):
        report.error(f"privacy-presets.json: missing preset {preset_name!r}")
        return
    mapping = {
        "tracker_protection": ("tracker_protection", "mode"),
        "third_party_storage": ("third_party_storage",),
        "fingerprinting_protection": ("fingerprinting_protection",),
        "referrer_policy": ("referrer", "policy"),
        "https_first": ("https_first",),
        "dns_mode": ("dns", "mode"),
        "safe_browsing_mode": ("safe_browsing", "mode"),
        "telemetry_mode": ("telemetry", "mode"),
        "search_suggestions": ("search_suggestions",),
        "crash_reports_mode": ("crash_reports", "mode"),
    }
    for preset_key, default_path in mapping.items():
        value: Any = privacy
        for part in default_path:
            if not isinstance(value, dict) or part not in value:
                value = "<missing>"
                break
            value = value[part]
        if preset.get(preset_key) != value:
            report.error(
                "privacy default mismatch: configuration.privacy."
                + ".".join(default_path)
                + f" = {value!r} but preset {preset_name}.{preset_key} = {preset.get(preset_key)!r}"
            )

    # No remote or account-requiring service may be enabled by default.
    checks = [
        (("privacy", "telemetry", "mode"), "off"),
        (("privacy", "crash_reports", "mode"), "off"),
        (("privacy", "safe_browsing", "mode"), "off"),
        (("privacy", "search_suggestions"), False),
        (("privacy", "tracker_protection", "list_source"), "bundled"),
        (("privacy", "tracker_protection", "allow_remote_updates"), False),
        (("privacy", "network", "dns_prefetch"), False),
        (("privacy", "network", "preconnect"), False),
        (("privacy", "network", "link_prefetch"), False),
        (("ownership", "sync", "enabled"), False),
        (("ownership", "encryption", "at_rest"), "off"),
        (("extensions", "third_party_sources"), False),
        (("search", "provider"), None),
        (("privacy", "dns", "mode"), "system"),
    ]
    for key_path, expected in checks:
        value = defaults
        for part in key_path:
            if not isinstance(value, dict) or part not in value:
                value = "<missing>"
                break
            value = value[part]
        if value != expected:
            report.error(
                f"privacy-safe default violated: {'.'.join(key_path)} = {value!r}, expected {expected!r}"
            )


def check_links(root: Path, report: Report) -> None:
    markdown_files = sorted(
        p for p in root.rglob("*.md")
        if not any(part in SKIP_DIR_NAMES for part in p.relative_to(root).parts)
    )
    for path in markdown_files:
        lines = path.read_text(encoding="utf-8").splitlines()
        in_fence = False
        for number, line in enumerate(lines, start=1):
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for match in LINK_RE.finditer(line):
                target = match.group(1).strip()
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target = target.split("#", 1)[0].split(" ", 1)[0]
                if not target:
                    continue
                report.counts["links_checked"] += 1
                resolved = (path.parent / target).resolve()
                try:
                    resolved.relative_to(root.resolve())
                except ValueError:
                    report.error(f"{rel(path, root)}:{number}: link escapes root: {target}")
                    continue
                if not resolved.exists():
                    report.error(f"{rel(path, root)}:{number}: broken relative link: {target}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[2],
        help="Path to the browser/ project root",
    )
    args = parser.parse_args()
    root = args.root.resolve()
    summary = Report()

    if not root.is_dir():
        print(f"error: root is not a directory: {root}", file=sys.stderr)
        return 2

    check_required_paths(root, summary)
    check_readmes(root, summary)
    check_cmake_files(root, summary)
    check_json_and_schemas(root, summary)
    check_links(root, summary)

    for warning in summary.warnings:
        print(f"WARNING: {warning}")
    for error in summary.errors:
        print(f"ERROR: {error}")
    print(
        "Scaffold summary: "
        f"{summary.counts['required_directories']} required directories, "
        f"{summary.counts['readmes']} README files, "
        f"{summary.counts['json_files']} JSON files, "
        f"{summary.counts['schemas']} schemas, "
        f"{summary.counts['schema_validated_files']} schema-validated files, "
        f"{summary.counts['links_checked']} relative links checked."
    )
    if summary.errors:
        print(f"FAILED: {len(summary.errors)} error(s).")
        return 1
    print("PASS: layout scaffold is valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
