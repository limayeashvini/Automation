"""
Create the empty folder/file structure for the Easebuzz QA automation project.

Usage:
    python template.py            # creates structure next to this file
    python template.py <target>   # creates structure in <target>

Only empty files and folders are created; existing files are never touched.
"""
import sys
from pathlib import Path

FILES = [
    "README.md",
    "requirements.txt",
    "pytest.ini",
    ".gitignore",

    "task1_api_requests/fetch_posts.py",
    "task1_api_requests/output/.gitkeep",

    "task2_pytest_suite/__init__.py",
    "task2_pytest_suite/conftest.py",
    "task2_pytest_suite/schemas.py",
    "task2_pytest_suite/test_api.py",

    "task3_postman/JSONPlaceholder.postman_collection.json",
    "task3_postman/README.md",

    "task4_selenium/__init__.py",
    "task4_selenium/conftest.py",
    "task4_selenium/pages/__init__.py",
    "task4_selenium/pages/base_page.py",
    "task4_selenium/pages/practice_page.py",
    "task4_selenium/test_automation_practice.py",
    "task4_selenium/screenshots/.gitkeep",

    "task5_strategy/answers.md",
]


def create_structure(root: Path) -> None:
    for rel_path in FILES:
        path = root / rel_path
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            print(f"skip    {rel_path}")
            continue
        path.touch()
        print(f"create  {rel_path}")
    print(f"\nDone: {root.resolve()}")


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
    create_structure(target)
