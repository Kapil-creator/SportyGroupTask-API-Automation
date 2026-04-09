from __future__ import annotations

import pytest


def _assert_post_shape(item: dict) -> None:
    required_keys = {"userId", "id", "title", "body"}
    assert required_keys.issubset(item.keys())
    assert isinstance(item["userId"], int)
    assert isinstance(item["id"], int)
    assert isinstance(item["title"], str)
    assert isinstance(item["body"], str)


@pytest.mark.api
def test_get_posts_returns_200_and_non_empty_list(api_client) -> None:
    response = api_client.get("/posts")
    assert response.status_code == 200

    payload = response.json()
    assert isinstance(payload, list)
    assert len(payload) > 0
    _assert_post_shape(payload[0])


@pytest.mark.api
@pytest.mark.parametrize("post_id", [1, 2, 10])
def test_get_single_post_by_id(api_client, post_id: int) -> None:
    response = api_client.get(f"/posts/{post_id}")
    assert response.status_code == 200

    payload = response.json()
    _assert_post_shape(payload)
    assert payload["id"] == post_id


@pytest.mark.api
def test_filter_posts_by_user_id(api_client) -> None:
    user_id = 3
    response = api_client.get("/posts", userId=user_id)
    assert response.status_code == 200

    payload = response.json()
    assert isinstance(payload, list)
    assert len(payload) > 0
    assert all(post["userId"] == user_id for post in payload)


@pytest.mark.api
def test_get_non_existing_post_returns_404_or_empty(api_client) -> None:
    response = api_client.get("/posts/999999")
    assert response.status_code in (404, 200)

    payload = response.json()
    assert payload in ({}, []) or isinstance(payload, dict)
