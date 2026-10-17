import copy


def make_entry(**overrides):
    """Build a minimal, policy-valid upstream entry, with deep-mergeable overrides.

    Pass a partial `license` dict to override just those sub-fields; every
    other field is a full replacement.
    """
    base = {
        "name": "Test Project",
        "url": "https://example.com/test-project",
        "kind": "reference",
        "license": {
            "declared": "Apache-2.0",
            "verified": "Apache-2.0",
            "verified_at": "2026-01-01",
            "notes": None,
        },
        "tier": "allowed",
        "status": "approved",
        "targets": ["protocol"],
        "clean_room": "not_required",
        "watch": None,
        "last_reviewed_version": None,
        "reviewed_at": None,
        "notes": None,
    }
    license_override = overrides.pop("license", None)
    entry = copy.deepcopy(base)
    entry.update(overrides)
    if license_override is not None:
        entry["license"].update(license_override)
    return entry
