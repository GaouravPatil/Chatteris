import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))


def test_placeholder():
    """Placeholder test so pytest does not fail with no tests found."""
    assert 1 + 1 == 2


def test_env_vars():
    """Verify critical env vars are present in CI environment."""
    assert os.environ.get("SECRET_KEY") is not None
    assert os.environ.get("REDIS_ENDPOINT_URL") is not None
