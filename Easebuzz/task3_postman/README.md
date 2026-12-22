# Task 3 - Postman Automation

Collection: `JSONPlaceholder.postman_collection.json` (v2.1)

| Request | Tests |
|---------|-------|
| GET /posts | Status 200, all posts have userId/id/title/body |
| POST /posts | Status 201, response title/body match request |
| DELETE /posts/{{postId}} | Status 200 or 204 |

**Run:** Postman > Import collection > Run
**CLI:** `newman run task3_postman/JSONPlaceholder.postman_collection.json`
