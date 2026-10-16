import pytest

from scripts.validate_upstreams import load_schema
from tests.helpers import make_entry


@pytest.fixture
def schema():
    return load_schema()


@pytest.fixture
def valid_entry():
    return make_entry()
