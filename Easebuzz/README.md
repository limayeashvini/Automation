# Easebuzz QA Automation Assignment

## 1. Get the code

```bash
git clone https://github.com/limayeashvini/Automation.git
cd Automation/Easebuzz
```

## 2. Setup

```bash
python -m venv venv
venv\Scripts\activate          # Windows (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
```

Task 4 needs Google Chrome. Task 3 from the command line needs Node.js and `npm install -g newman`.

## 3. Run

| Task | Command |
|------|---------|
| 1 | `python task1_api_requests/fetch_posts.py` |
| 2 | `pytest task2_pytest_suite -v` |
| 3 | Postman: Import `task3_postman/JSONPlaceholder.postman_collection.json` > Run, or `newman run task3_postman/JSONPlaceholder.postman_collection.json` |
| 4 | `pytest task4_selenium -v --headless` |
| 5 | Read `task5_strategy/answers.md` |

## Tasks

1. **API automation:** fetches all posts from JSONPlaceholder, checks status 200 and the required keys, and saves the first 5 posts to `task1_api_requests/output/first_5_posts.json`.
2. **Pytest suite:** 10 API tests covering response time under 2 s, pydantic schema validation, and a parameterized test over `/posts`, `/comments` and `/users`.
3. **Postman:** a collection with GET, POST and DELETE `/posts` requests, each with test scripts (status codes, matching title/body).
4. **Selenium UI:** 13 Page Object Model tests on the Rahul Shetty Academy practice page (radio, dropdown, checkbox, alerts, table, hover); failed tests save screenshots.
5. **Strategy:** short answers on handling flaky tests and on fixing QA gaps after missed production bugs.
