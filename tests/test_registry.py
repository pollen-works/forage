from pathlib import Path

from scripts.validate_upstreams import load_registry, validate_registry

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_real_upstreams_file_is_valid(schema):
    entries = load_registry(REPO_ROOT / "upstreams.yaml")
    errors = validate_registry(entries, schema)
    assert errors == []
