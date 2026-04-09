from dataclasses import dataclass


@dataclass(frozen=True)
class ApiSettings:
    base_url: str = "https://jsonplaceholder.typicode.com"
    timeout_seconds: int = 20


api_settings = ApiSettings()
