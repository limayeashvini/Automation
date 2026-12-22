"""Task 1: Fetch posts, validate, and save the first 5 to JSON."""
import json
import sys
from pathlib import Path
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
REQUIRED_KEYS = {"userId", "id", "title", "body"}
OUTPUT_FILE = Path(__file__).parent / "output" / "first_5_posts.json"
def fetch_posts():
#Fetch all posts and assert the status code is 200.
    response = requests.get(f"{BASE_URL}/posts", timeout=10)
    assert response.status_code == 200, (
    f"Expected status 200, got {response.status_code}"
    )
    return response.json()
def validate_posts(posts):
#Verify every post contains the required keys.
    assert isinstance(posts, list) and posts, "Response is not a non-empty list"
    errors = []
    for index, post in enumerate(posts):
        missing = REQUIRED_KEYS - post.keys()
        if missing:
            errors.append(f"post[{index}] (id={post.get('id')}) missing {sorted(missing)}")
    assert not errors, "Key validation failed:\n" + "\n".join(errors)
def save_posts(posts, path=OUTPUT_FILE):
    #Save the given posts to a JSON file.
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(posts, indent=2), encoding="utf-8")
    return path


def main():
    try:
        posts = fetch_posts()
        validate_posts(posts)
        saved = save_posts(posts[:5])
    except (requests.RequestException, ValueError, AssertionError) as exc:
        print(f"FAILED: {exc}")
        sys.exit(1)
    print(f"Status 200 OK - {len(posts)} posts fetched")
    print(f"All posts contain keys: {sorted(REQUIRED_KEYS)}")
    print(f"First 5 posts saved to: {saved}")


if __name__ == "__main__":
    main()
