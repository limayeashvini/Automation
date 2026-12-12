# Easebuzz QA Automation Assignment

## Setup

```bash
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
```

### requirements.txt

| Package | Version | Used for |
|---------|---------|----------|
| requests | >=2.31 | API automation (Task 1) |
| pytest | >=8.0 | Test framework |
| pytest-html | >=4.1 | HTML test reports |
| pydantic | >=2.5 | Schema validation |
| jsonschema | >=4.20 | Schema validation |
| selenium | >=4.20 | UI automation |

Task 3 (optional, command line only) also needs **newman**, which is an npm package, not a pip package. Install [Node.js LTS](https://nodejs.org), then run `npm install -g newman`.

## Run

Run every command from the project root, with the virtual environment active.

| Task | Command |
|------|---------|
| 1. API automation | `python task1_api_requests/fetch_posts.py` |
| 2. Pytest API suite | `pytest task2_pytest_suite -v` |
| 3. Postman collection | Postman: Import `task3_postman/JSONPlaceholder.postman_collection.json` > Run collection |
|  | CLI: `newman run task3_postman/JSONPlaceholder.postman_collection.json` |
| 4. Selenium UI tests | `pytest task4_selenium -v --headless` |
| 5. Strategy answers | Read [`task5_strategy/answers.md`](task5_strategy/answers.md) |

More options:

```bash
pytest -v --headless                 # Task 2 + Task 4 together
pytest -v -m api                     # only API tests (Task 2)
pytest -v -m ui --headless           # only UI tests (Task 4)
pytest task4_selenium -v             # Task 4 with a visible browser
pytest -v --headless --html=reports/report.html --self-contained-html   # HTML report
```

Task 4 needs Google Chrome installed; Selenium downloads the matching ChromeDriver automatically. Failed UI tests save a screenshot to `task4_selenium/screenshots/`.

## Task 1: API Automation Using Requests

Folder: `task1_api_requests/`

The script `fetch_posts.py` uses the public API `https://jsonplaceholder.typicode.com/posts` to:

1. Fetch all posts.
2. Check that the response status code is 200.
3. Check that every post has the keys `userId`, `id`, `title` and `body`.
4. Save the first 5 posts to `task1_api_requests/output/first_5_posts.json`.

If the request fails, the status code is not 200, or a post is missing a key, the script prints `FAILED: <reason>` and exits with code 1.

### Expected output

```
Status 200 OK - 100 posts fetched
All posts contain keys: ['body', 'id', 'title', 'userId']
First 5 posts saved to: ...\task1_api_requests\output\first_5_posts.json
```

## Task 2: Pytest Test Suite

Folder: `task2_pytest_suite/`

A pytest suite for the same API, covering response time under 2 seconds, schema validation with pydantic, and a parameterized test over `/posts`, `/comments` and `/users`.

| File | Purpose |
|------|---------|
| `conftest.py` | Fixtures: `base_url`, shared `api_session`, `get("/endpoint")` helper |
| `schemas.py` | Strict pydantic models: `Post`, `Comment`, `User` (with `Address`, `Geo`, `Company`) |
| `test_api.py` | The tests (all marked `api`) |

### Tests

| Test | What it checks |
|------|----------------|
| `test_posts_status_code` | `/posts` returns 200 |
| `test_posts_response_time` | `/posts` responds in under 2 seconds |
| `test_posts_schema` | Every post matches the `Post` model |
| `test_endpoint[posts / comments / users]` | Status 200, JSON content type, under 2 seconds, expected item count (100 / 500 / 10), every item matches its model |
| `test_single_resource[post-1 / comment-1 / user-1]` | `/posts/1`, `/comments/1`, `/users/1` each return one valid item with id 1 |
| `test_missing_post_returns_404` | `/posts/9999` returns 404 |

## Task 3: Postman Automation

Folder: `task3_postman/`

A Postman collection (`JSONPlaceholder.postman_collection.json`, Collection v2.1) with test scripts on every request.

### Requests

| Request | Tests |
|---------|-------|
| GET /posts | Status 200, response time under 2000 ms, response is a non-empty array, every post has `userId`/`id`/`title`/`body` |
| POST /posts | Status 201, response title and body match what was sent, a new id is returned |
| DELETE /posts/{{postId}} | Status 200 or 204, response time under 2000 ms |

Collection variables: `baseUrl`, `postId` (default 1), and `postTitle` / `postBody`. A pre-request script sets `postTitle` / `postBody` before each POST.

### Export for submission

In Postman: collection > **...** > **Export** > **Collection v2.1**, then save over `task3_postman/JSONPlaceholder.postman_collection.json`.

## Task 4: Selenium with Pytest

Folder: `task4_selenium/`
Site: `https://rahulshettyacademy.com/AutomationPractice/`

UI tests written with Selenium and pytest using the Page Object Model: locators and actions live in `pages/practice_page.py`, shared explicit-wait helpers in `pages/base_page.py`, and the tests in `test_automation_practice.py` (all marked `ui`). Each test opens its own browser; a failing test saves a screenshot.

### Tests

| Test | What it checks |
|------|----------------|
| `test_radio_button[radio1 / radio2 / radio3]` | Each radio button can be selected |
| `test_autocomplete` | Typing "Ind" and picking "India" fills the field |
| `test_dropdown[Option1 / Option2 / Option3]` | Each dropdown option can be selected |
| `test_checkbox` | Checkbox 1 ticks, then unticks |
| `test_alert` | The alert shows the entered name, then is accepted |
| `test_confirm_dismiss` | The confirm box shows its question, then is dismissed |
| `test_hide_show_textbox` | The textbox hides, then shows again |
| `test_web_table` | The course table has 10 rows with valid prices |
| `test_mouse_hover_top` | Hovering the menu and clicking "Top" goes to `#top` |

## Task 5: Strategy & Leadership

Folder: `task5_strategy/`

Short written answers to two leadership scenarios, in [`task5_strategy/answers.md`](task5_strategy/answers.md):

1. Handling dropping sprint velocity caused by flaky automation tests (team of 4 QA engineers).
2. Fixing gaps in process and testing after 2 critical bugs reported by the client were missed in QA.
