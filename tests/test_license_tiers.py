import pytest

from scripts.validate_upstreams import tier_for_license


@pytest.mark.parametrize(
    "identifier,expected_tier",
    [
        # Software/code licenses (LICENSE_POLICY.md §4.1)
        ("MIT", "allowed"),
        ("Apache-2.0", "allowed"),
        ("BSD-2-Clause", "allowed"),
        ("BSD-3-Clause", "allowed"),
        ("ISC", "allowed"),
        ("Zlib", "allowed"),
        ("PostgreSQL", "allowed"),
        ("MPL-2.0", "careful"),
        ("LGPL-2.1", "careful"),
        ("LGPL-3.0", "careful"),
        ("EPL-2.0", "careful"),
        ("GPL-3.0-or-later", "banned"),
        ("AGPL-3.0-only", "banned"),
        ("SSPL-1.0", "banned"),
        ("BUSL-1.1", "banned"),
        ("Elastic-2.0", "banned"),
        ("Commons-Clause", "banned"),
        ("NONE", "banned"),
        # Documentation/specification licenses (LICENSE_POLICY.md §4.2)
        ("CC-BY-4.0", "allowed"),
        ("CC0-1.0", "allowed"),
        ("CC-BY-SA-4.0", "careful"),
        ("CC-BY-NC-4.0", "banned"),
        ("CC-BY-ND-4.0", "banned"),
        ("CC-BY-NC-SA-4.0", "banned"),
        # Unlisted / absent
        ("WTFPL", "unknown"),
        (None, "unknown"),
        # Explicit single LicenseRef entries (LICENSE_POLICY.md §4.2) —
        # not a general rule for LicenseRef-*, see test below.
        ("LicenseRef-AMT-MTConnect", "careful"),
        ("LicenseRef-OASIS-MQTT", "allowed"),
    ],
)
def test_tier_for_license(identifier, expected_tier):
    assert tier_for_license(identifier) == expected_tier


def test_unlisted_license_ref_is_unknown():
    """Only LicenseRef-AMT-MTConnect and LicenseRef-OASIS-MQTT are
    explicitly mapped; any other LicenseRef-* identifier must still fall
    through to 'unknown' — there is no general rule for the LicenseRef-
    prefix."""
    assert tier_for_license("LicenseRef-Teste") == "unknown"
