from __future__ import annotations

import requests

from src.core.settings import api_settings


class JsonPlaceholderClient:
    def __init__(self) -> None:
        self.base_url = api_settings.base_url
        self.timeout = api_settings.timeout_seconds

    def get(self, path: str, **params):
        return requests.get(
            f"{self.base_url}{path}",
            params=params or None,
            timeout=self.timeout,
        )
