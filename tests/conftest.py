from __future__ import annotations

import pytest

from src.api.jsonplaceholder_client import JsonPlaceholderClient


@pytest.fixture(scope="session")
def api_client() -> JsonPlaceholderClient:
    return JsonPlaceholderClient()
