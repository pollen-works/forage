from scripts.validate_upstreams import validate_registry
from tests.helpers import make_entry


def test_missing_required_field_is_rejected(schema):
    entry = make_entry()
    del entry["kind"]
    errors = validate_registry([entry], schema)
    assert any("schema violation" in e for e in errors)


def test_invalid_enum_value_is_rejected(schema):
    entry = make_entry(kind="not-a-real-kind")
    errors = validate_registry([entry], schema)
    assert any("schema violation" in e for e in errors)


def test_registry_must_be_a_list(schema):
    errors = validate_registry({"not": "a list"}, schema)
    assert len(errors) == 1
    assert "list" in errors[0]


def test_additional_properties_rejected(schema):
    entry = make_entry()
    entry["unexpected_field"] = "nope"
    errors = validate_registry([entry], schema)
    assert any("schema violation" in e for e in errors)
