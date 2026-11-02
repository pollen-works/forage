#!/usr/bin/env python3
"""Validate upstreams.yaml against the schema and the Forage license policy.

Usage:
    python scripts/validate_upstreams.py [path/to/upstreams.yaml]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator

REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = REPO_ROOT / "schemas" / "upstream.schema.json"
DEFAULT_REGISTRY_PATH = REPO_ROOT / "upstreams.yaml"

# Rule 6: single source of truth for known Pollen repositories.
KNOWN_POLLEN_REPOS = {
    "protocol",
    "forage",
    "collector",
    "link",
    "favo",
    "vision",
    "hive",
    "infra",
    "docs",
    "website",
    "prumo",
    "apis",
}

# LICENSE_POLICY.md §4.1 — software/code license tiers.
SOFTWARE_LICENSE_TIERS = {
    "MIT": "allowed",
    "Apache-2.0": "allowed",
    "BSD-2-Clause": "allowed",
    "BSD-3-Clause": "allowed",
    "ISC": "allowed",
    "Zlib": "allowed",
    "PostgreSQL": "allowed",
    "MPL-2.0": "careful",
    "LGPL-2.1": "careful",
    "LGPL-3.0": "careful",
    "EPL-2.0": "careful",
    "GPL-1.0-only": "banned",
    "GPL-2.0-only": "banned",
    "GPL-3.0-only": "banned",
    "GPL-1.0-or-later": "banned",
    "GPL-2.0-or-later": "banned",
    "GPL-3.0-or-later": "banned",
    "AGPL-1.0-only": "banned",
    "AGPL-3.0-only": "banned",
    "AGPL-3.0-or-later": "banned",
    "SSPL-1.0": "banned",
    "BUSL-1.1": "banned",
    "Elastic-2.0": "banned",
    "Commons-Clause": "banned",
    # Sentinel for a verified absence of any license file. Absence of a
    # license means all rights reserved (LICENSE_POLICY.md §4.1).
    "NONE": "banned",
}

# LICENSE_POLICY.md §4.2 — documentation/specification license tiers.
DOC_LICENSE_TIERS = {
    "CC-BY-4.0": "allowed",
    "CC0-1.0": "allowed",
    "CC-BY-SA-4.0": "careful",
    # Explicit, single entry for AMT's custom MTConnect specification
    # license only — NOT a general rule for LicenseRef-* identifiers,
    # which still fall through to "unknown" below. Classification is
    # based on the clean-room analysis of what this specific license
    # permits/forbids in decisions/mtconnect.md Facts §1 (verbatim-only,
    # revocable, non-sublicensable copying), not merely on having found
    # a license. See LICENSE_POLICY.md §4.2.
    "LicenseRef-AMT-MTConnect": "careful",
    # Explicit, single entry for the OASIS MQTT specification's own
    # Notices section only — NOT a general rule for LicenseRef-*
    # identifiers, which still fall through to "unknown" below.
    # Classification is based on the clean-room analysis in
    # decisions/mqtt.md Facts §1 (perpetual, irrevocable permission to
    # copy/distribute/explain/assist-in-implementing, no modification of
    # the document itself) — materially less restrictive than
    # LicenseRef-AMT-MTConnect's revocable grant above, hence "allowed"
    # rather than "careful". See LICENSE_POLICY.md §4.2.
    "LicenseRef-OASIS-MQTT": "allowed",
}

VALID_TIERS = {"allowed", "careful", "banned", "unknown"}


def _is_banned_cc_variant(identifier: str) -> bool:
    """CC-BY-NC-* and CC-BY-ND-* (any version) are banned for copying/adapting text."""
    upper = identifier.upper()
    return upper.startswith("CC-BY-NC") or upper.startswith("CC-BY-ND")


def tier_for_license(identifier: str | None) -> str:
    """Map a license identifier to its policy tier, per LICENSE_POLICY.md §4.

    Returns "unknown" for None, or for any identifier not present in either
    table and not recognized as a banned Creative Commons variant.
    """
    if identifier is None:
        return "unknown"
    if _is_banned_cc_variant(identifier):
        return "banned"
    if identifier in SOFTWARE_LICENSE_TIERS:
        return SOFTWARE_LICENSE_TIERS[identifier]
    if identifier in DOC_LICENSE_TIERS:
        return DOC_LICENSE_TIERS[identifier]
    return "unknown"


def load_schema() -> dict[str, Any]:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def load_registry(path: Path) -> Any:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _schema_errors(entry: dict[str, Any], schema: dict[str, Any], label: str) -> list[str]:
    validator = Draft202012Validator(schema)
    errors = []
    for err in sorted(validator.iter_errors(entry), key=lambda e: list(e.path)):
        location = "/".join(str(p) for p in err.path) or "<root>"
        errors.append(f"{label}: schema violation at '{location}': {err.message}")
    return errors


def check_rule_1(entry: dict[str, Any], name: str) -> list[str]:
    """Rule 1: tier banned requires kind reference."""
    if entry.get("tier") == "banned" and entry.get("kind") != "reference":
        return [
            f"{name}: rule 1 violated — tier 'banned' requires kind 'reference', "
            f"got kind '{entry.get('kind')}'."
        ]
    return []


def check_rule_2(entry: dict[str, Any], name: str) -> list[str]:
    """Rule 2: kind code-source requires tier allowed."""
    if entry.get("kind") == "code-source" and entry.get("tier") != "allowed":
        return [
            f"{name}: rule 2 violated — kind 'code-source' requires tier 'allowed', "
            f"got tier '{entry.get('tier')}'."
        ]
    return []


def check_rule_3(entry: dict[str, Any], name: str) -> list[str]:
    """Rule 3: kind dependency requires tier allowed/careful; careful needs
    status approved and a justification in license.notes."""
    errors = []
    if entry.get("kind") != "dependency":
        return errors
    tier = entry.get("tier")
    if tier not in ("allowed", "careful"):
        errors.append(
            f"{name}: rule 3 violated — kind 'dependency' requires tier 'allowed' "
            f"or 'careful', got tier '{tier}'."
        )
        return errors
    if tier == "careful":
        if entry.get("status") != "approved":
            errors.append(
                f"{name}: rule 3 violated — kind 'dependency' with tier 'careful' "
                f"requires status 'approved', got status '{entry.get('status')}'."
            )
        notes = (entry.get("license") or {}).get("notes")
        if not notes or not str(notes).strip():
            errors.append(
                f"{name}: rule 3 violated — kind 'dependency' with tier 'careful' "
                f"requires a non-empty justification in license.notes."
            )
    return errors


def check_rule_4(entry: dict[str, Any], name: str) -> list[str]:
    """Rule 4: status approved requires license.verified set (not null)."""
    if entry.get("status") == "approved" and (entry.get("license") or {}).get("verified") is None:
        return [
            f"{name}: rule 4 violated — status 'approved' requires license.verified "
            f"to be set, but it is null."
        ]
    return []


def check_rule_5(entry: dict[str, Any], name: str) -> list[str]:
    """Rule 5: targets including collector requires kind dependency,
    kind reference, or kind code-source with tier allowed. kind: reference
    is exempt regardless of tier because, by definition (LICENSE_POLICY.md
    §2), it never embeds, vendors, or depends on upstream code — so it
    carries none of the on-device license risk this rule exists to
    prevent. A banned-tier reference targeting collector is still only
    permitted through the clean-room process (see rule 8)."""
    targets = entry.get("targets") or []
    if "collector" not in targets:
        return []
    kind = entry.get("kind")
    tier = entry.get("tier")
    ok = kind in ("dependency", "reference") or (kind == "code-source" and tier == "allowed")
    if not ok:
        return [
            f"{name}: rule 5 violated — targets include 'collector', so kind "
            f"must be 'dependency', 'reference', or 'code-source' with tier "
            f"'allowed' (got kind='{kind}', tier='{tier}')."
        ]
    return []


def check_rule_6(entry: dict[str, Any], name: str) -> list[str]:
    """Rule 6: every target must be a known Pollen repository."""
    errors = []
    for target in entry.get("targets") or []:
        if target not in KNOWN_POLLEN_REPOS:
            errors.append(
                f"{name}: rule 6 violated — unknown target repository '{target}' "
                f"(known repositories: {sorted(KNOWN_POLLEN_REPOS)})."
            )
    return errors


def check_rule_7(entry: dict[str, Any], name: str) -> list[str]:
    """Rule 7: tier must be coherent with license.verified (or declared,
    if not yet verified) per the license tables. Anything outside the
    tables must be 'unknown'."""
    license_block = entry.get("license") or {}
    reference_id = license_block.get("verified")
    if reference_id is None:
        reference_id = license_block.get("declared")
    expected_tier = tier_for_license(reference_id)
    actual_tier = entry.get("tier")
    if actual_tier != expected_tier:
        return [
            f"{name}: rule 7 violated — license identifier '{reference_id}' maps to "
            f"tier '{expected_tier}', but entry declares tier '{actual_tier}'."
        ]
    return []


def check_rule_8(entry: dict[str, Any], name: str) -> list[str]:
    """Rule 8: tier banned requires clean_room to be 'required' or 'followed'
    (LICENSE_POLICY.md §8). A banned-tier reference may only exist through
    the clean-room process; it MUST NOT be 'not_required'."""
    if entry.get("tier") != "banned":
        return []
    clean_room = entry.get("clean_room")
    if clean_room not in ("required", "followed"):
        return [
            f"{name}: rule 8 violated — tier 'banned' requires clean_room to be "
            f"'required' or 'followed', got clean_room='{clean_room}'."
        ]
    return []


def check_rule_9(entry: dict[str, Any], name: str) -> list[str]:
    """Rule 9: tier unknown requires clean_room other than 'not_required'
    (LICENSE_POLICY.md §8). Until the license is identified, the upstream
    MUST be treated as potentially restricted; clean_room records the
    provisional stance until the tier is reassessed."""
    if entry.get("tier") != "unknown":
        return []
    if entry.get("clean_room") == "not_required":
        return [
            f"{name}: rule 9 violated — tier 'unknown' MUST NOT have "
            f"clean_room 'not_required' until the license is verified and "
            f"the tier reassessed."
        ]
    return []


RULE_CHECKS = [
    check_rule_1,
    check_rule_2,
    check_rule_3,
    check_rule_4,
    check_rule_5,
    check_rule_6,
    check_rule_7,
    check_rule_8,
    check_rule_9,
]


def validate_registry(entries: Any, schema: dict[str, Any]) -> list[str]:
    """Validate a list of upstream entries against the schema and all policy
    rules. Returns a list of human-readable error strings (empty if valid)."""
    errors: list[str] = []

    if not isinstance(entries, list):
        return ["upstreams.yaml must contain a YAML list of upstream entries."]

    for index, entry in enumerate(entries):
        name = entry.get("name", f"<entry #{index}>") if isinstance(entry, dict) else f"<entry #{index}>"

        if not isinstance(entry, dict):
            errors.append(f"{name}: entry is not a mapping/object.")
            continue

        schema_errs = _schema_errors(entry, schema, name)
        errors.extend(schema_errs)
        if schema_errs:
            # Skip business-rule checks on structurally invalid entries;
            # required fields may be missing or malformed.
            continue

        for check in RULE_CHECKS:
            errors.extend(check(entry, name))

    return errors


def main(argv: list[str] | None = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    registry_path = Path(argv[0]) if argv else DEFAULT_REGISTRY_PATH

    schema = load_schema()
    entries = load_registry(registry_path)

    errors = validate_registry(entries, schema)

    if errors:
        print(f"FAILED: {len(errors)} error(s) in {registry_path}:\n")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"OK: {len(entries)} upstream entries in {registry_path} are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
