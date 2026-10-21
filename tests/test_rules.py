from scripts.validate_upstreams import KNOWN_POLLEN_REPOS, validate_registry
from tests.helpers import make_entry


def errors_for(entry, schema):
    return validate_registry([entry], schema)


def test_valid_entry_has_no_errors(valid_entry, schema):
    assert errors_for(valid_entry, schema) == []


def test_rule_1_banned_requires_reference_kind(schema):
    entry = make_entry(
        kind="dependency",
        tier="banned",
        license={"declared": "GPL-3.0-or-later", "verified": "GPL-3.0-or-later"},
    )
    errors = errors_for(entry, schema)
    assert any("rule 1" in e for e in errors)


def test_rule_2_code_source_requires_allowed_tier(schema):
    entry = make_entry(
        kind="code-source",
        tier="careful",
        license={"declared": "EPL-2.0", "verified": "EPL-2.0"},
    )
    errors = errors_for(entry, schema)
    assert any("rule 2" in e for e in errors)


def test_rule_3_dependency_requires_allowed_or_careful_tier(schema):
    entry = make_entry(
        kind="dependency",
        tier="unknown",
        status="pending",
        license={"declared": None, "verified": None},
    )
    errors = errors_for(entry, schema)
    assert any("rule 3" in e for e in errors)


def test_rule_3_careful_dependency_requires_approved_status(schema):
    entry = make_entry(
        kind="dependency",
        tier="careful",
        status="pending",
        license={
            "declared": "EPL-2.0",
            "verified": "EPL-2.0",
            "notes": "Used as a vendored dependency without modification.",
        },
    )
    errors = errors_for(entry, schema)
    assert any("rule 3" in e for e in errors)


def test_rule_3_careful_dependency_requires_notes_justification(schema):
    entry = make_entry(
        kind="dependency",
        tier="careful",
        status="approved",
        license={"declared": "EPL-2.0", "verified": "EPL-2.0", "notes": None},
    )
    errors = errors_for(entry, schema)
    assert any("rule 3" in e for e in errors)


def test_rule_4_approved_requires_verified_license(schema):
    entry = make_entry(
        status="approved",
        license={"declared": "Apache-2.0", "verified": None, "verified_at": None},
    )
    errors = errors_for(entry, schema)
    assert any("rule 4" in e for e in errors)


def test_rule_5_collector_target_allows_reference_regardless_of_tier(schema):
    """kind: reference is exempt from rule 5 even at tier: allowed, since by
    definition (LICENSE_POLICY.md §2) it never embeds upstream code."""
    entry = make_entry(
        kind="reference",
        tier="allowed",
        targets=["collector"],
    )
    errors = errors_for(entry, schema)
    assert errors == []


def test_rule_5_collector_target_allows_allowed_code_source(schema):
    entry = make_entry(
        kind="code-source",
        tier="allowed",
        targets=["collector"],
    )
    errors = errors_for(entry, schema)
    assert errors == []


def test_rule_5_collector_target_rejects_careful_code_source(schema):
    """kind: code-source still requires tier: allowed for a collector
    target; rule 5 continues to reject a non-allowed code-source tier."""
    entry = make_entry(
        kind="code-source",
        tier="careful",
        status="approved",
        license={
            "declared": "EPL-2.0",
            "verified": "EPL-2.0",
            "notes": "Vendored under careful tier.",
        },
        targets=["collector"],
    )
    errors = errors_for(entry, schema)
    assert any("rule 5" in e for e in errors)


def test_rule_5_banned_reference_collector_requires_clean_room(schema):
    """A banned-tier reference may target collector (rule 5 exempts
    kind: reference), but only through the clean-room process: rule 8
    still rejects clean_room: not_required for tier: banned."""
    entry = make_entry(
        kind="reference",
        tier="banned",
        license={"declared": "GPL-3.0-or-later", "verified": "GPL-3.0-or-later"},
        targets=["collector"],
        clean_room="not_required",
    )
    errors = errors_for(entry, schema)
    assert not any("rule 5" in e for e in errors)
    assert any("rule 8" in e for e in errors)


def test_rule_5_banned_reference_collector_passes_with_clean_room_required(schema):
    entry = make_entry(
        kind="reference",
        tier="banned",
        license={"declared": "GPL-3.0-or-later", "verified": "GPL-3.0-or-later"},
        targets=["collector"],
        clean_room="required",
    )
    errors = errors_for(entry, schema)
    assert errors == []


def test_rule_6_unknown_target_repository(schema):
    entry = make_entry(targets=["nonexistent"])
    errors = errors_for(entry, schema)
    assert any("rule 6" in e for e in errors)


def test_rule_6_every_known_repo_is_accepted(schema):
    """Every repository in KNOWN_POLLEN_REPOS must be a valid target —
    covers renames/additions (e.g. pruma -> prumo, apis) without
    hardcoding the list twice."""
    for repo in KNOWN_POLLEN_REPOS:
        entry = make_entry(targets=[repo])
        errors = errors_for(entry, schema)
        assert not any("rule 6" in e for e in errors), f"{repo} was rejected by rule 6"


def test_rule_7_tier_must_match_license(schema):
    entry = make_entry(
        tier="careful",
        license={"declared": "MIT", "verified": "MIT"},
    )
    errors = errors_for(entry, schema)
    assert any("rule 7" in e for e in errors)


def test_rule_7_uses_verified_over_declared(schema):
    # declared says MIT (allowed) but verified says EPL-2.0 (careful);
    # tier must follow the verified value.
    entry = make_entry(
        tier="careful",
        license={"declared": "MIT", "verified": "EPL-2.0"},
    )
    errors = errors_for(entry, schema)
    assert errors == []


def test_rule_7_license_ref_amt_mtconnect_passes_as_careful(schema):
    entry = make_entry(
        name="MTConnect",
        tier="careful",
        status="approved",
        clean_room="required",
        license={
            "declared": None,
            "verified": "LicenseRef-AMT-MTConnect",
            "notes": "See decisions/mtconnect.md.",
        },
    )
    errors = errors_for(entry, schema)
    assert errors == []


def test_rule_7_uses_declared_when_not_yet_verified(schema):
    entry = make_entry(
        tier="allowed",
        status="pending",
        license={"declared": "Apache-2.0", "verified": None, "verified_at": None},
    )
    errors = errors_for(entry, schema)
    assert errors == []


def test_rule_8_banned_missing_clean_room_is_rejected(schema):
    entry = make_entry(
        kind="reference",
        tier="banned",
        license={"declared": "GPL-3.0-or-later", "verified": "GPL-3.0-or-later"},
    )
    del entry["clean_room"]
    errors = errors_for(entry, schema)
    assert any("schema violation" in e for e in errors)


def test_clean_room_invalid_value_is_rejected(schema):
    entry = make_entry(clean_room="maybe")
    errors = errors_for(entry, schema)
    assert any("schema violation" in e for e in errors)


def test_rule_8_banned_with_not_required_clean_room_is_rejected(schema):
    entry = make_entry(
        kind="reference",
        tier="banned",
        license={"declared": "GPL-3.0-or-later", "verified": "GPL-3.0-or-later"},
        clean_room="not_required",
    )
    errors = errors_for(entry, schema)
    assert any("rule 8" in e for e in errors)


def test_rule_8_banned_with_required_clean_room_passes(schema):
    entry = make_entry(
        kind="reference",
        tier="banned",
        license={"declared": "GPL-3.0-or-later", "verified": "GPL-3.0-or-later"},
        clean_room="required",
    )
    errors = errors_for(entry, schema)
    assert errors == []


def test_rule_9_unknown_tier_with_not_required_clean_room_is_rejected(schema):
    entry = make_entry(
        tier="unknown",
        status="pending",
        license={"declared": None, "verified": None, "verified_at": None},
        clean_room="not_required",
    )
    errors = errors_for(entry, schema)
    assert any("rule 9" in e for e in errors)


def test_rule_9_unknown_tier_with_required_clean_room_passes(schema):
    entry = make_entry(
        tier="unknown",
        status="pending",
        license={"declared": None, "verified": None, "verified_at": None},
        clean_room="required",
    )
    errors = errors_for(entry, schema)
    assert errors == []
