"""Shared fixtures for the JSONPlaceholder API test suite."""
import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 10


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture(scope="session")
def api_session():
    """One HTTP session reused by every test."""
    with requests.Session() as session:
        session.headers.update({"Accept": "application/json"})
        yield session


@pytest.fixture
def get(api_session, base_url):
    """GET an endpoint, e.g. get("/posts")."""
    def _get(endpoint):
        return api_session.get(f"{base_url}{endpoint}", timeout=TIMEOUT)
    return _get
