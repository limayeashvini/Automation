# Task 5: Strategy & Leadership (Short Answers)

---

## 1) Flaky automation tests

> You are leading a team of 4 QA engineers. The sprint velocity is dropping due to flaky automation tests. How will you handle this situation?

- Quirantine flaky test cases beofre release. run it locally and check exact reason of flaky test cases.
- If it is implicit wait, change it to explicit wait and rerun test cases.
- Check for last 10 to 20 release cycles result of these TC and raise to stakeholders regarding flaky TC.
- Hence these tc will not break the build pipeline anymore+flaky test cases will be fixed.

---

## 2) Critical bugs missed in QA

> During production release, you find 2 critical bugs reported by the client that were missed in QA. What’s your approach to fix gaps in process and testing?

- Check the root cause of the critical bugs-raise it into jira.Upload all required logs and data/snaps
- Check what exactly missing in test data and automation suite that these bugs slipped into prod ENV.
- Once you get the fix-test it on test Env-add TC around these bugs.
- Share curated report regarding RCA
