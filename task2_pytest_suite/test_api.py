"""Task 2: Pytest suite for the JSONPlaceholder API (Task 1)."""
import pytest
from pydantic import ValidationError

from .schemas import Comment, Post, User

MAX_RESPONSE_TIME = 2.0  # seconds

ENDPOINTS = [
    pytest.param("/posts", Post, 100, id="posts"),
    pytest.param("/comments", Comment, 500, id="comments"),
    pytest.param("/users", User, 10, id="users"),
]


def validate_items(items, model):
    """Validate every item against the model; collect all failures."""
    errors = []
    for index, item in enumerate(items):
        try:
            model.model_validate(item)
        except ValidationError as exc:
            errors.append(f"item[{index}] id={item.get('id')}: {exc}")
    assert not errors, f"{len(errors)} item(s) failed {model.__name__} schema:\n" + "\n".join(errors[:5])


@pytest.mark.api
def test_posts_status_code(get):
    response = get("/posts")
    assert response.status_code == 200


@pytest.mark.api
def test_posts_response_time(get):
    response = get("/posts")
    elapsed = response.elapsed.total_seconds()
    assert elapsed < MAX_RESPONSE_TIME, f"Response took {elapsed:.3f}s (limit {MAX_RESPONSE_TIME}s)"


@pytest.mark.api
def test_posts_schema(get):
    response = get("/posts")
    validate_items(response.json(), Post)


@pytest.mark.api
@pytest.mark.parametrize("endpoint, model, expected_count", ENDPOINTS)
def test_endpoint(get, endpoint, model, expected_count):
    response = get(endpoint)

    assert response.status_code == 200
    assert response.headers["Content-Type"].startswith("application/json")

    elapsed = response.elapsed.total_seconds()
    assert elapsed < MAX_RESPONSE_TIME, f"{endpoint} took {elapsed:.3f}s"

    items = response.json()
    assert isinstance(items, list)
    assert len(items) == expected_count
    validate_items(items, model)


@pytest.mark.api
@pytest.mark.parametrize("endpoint, model", [
    pytest.param("/posts/1", Post, id="post-1"),
    pytest.param("/comments/1", Comment, id="comment-1"),
    pytest.param("/users/1", User, id="user-1"),
])
def test_single_resource(get, endpoint, model):
    response = get(endpoint)
    assert response.status_code == 200
    assert model.model_validate(response.json()).id == 1


@pytest.mark.api
def test_missing_post_returns_404(get):
    assert get("/posts/9999").status_code == 404
