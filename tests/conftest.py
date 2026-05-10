from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.storage import InMemoryTaskStore, get_store


@pytest.fixture()
def client() -> Iterator[TestClient]:
    fresh_store = InMemoryTaskStore()
    app.dependency_overrides[get_store] = lambda: fresh_store
    try:
        yield TestClient(app)
    finally:
        app.dependency_overrides.pop(get_store, None)
