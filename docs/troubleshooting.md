# Troubleshooting

| Symptom | Cause and fix |
|---|---|
| `SecretServiceNotAvailableException` / `PoetryKeyringError` in `poetry install` | Poetry asks the system keyring and it doesn't answer. `poetry config keyring.enabled false` ([Getting started](getting-started.md#poetry-and-the-system-keyring)) |
| `poetry run` says *Creating virtualenv* and then `ModuleNotFoundError` | New folder without `poetry install` |
| `ModuleNotFoundError` or an old API of another component | `pip install -r requirements_dev.txt` was skipped; the lock file pins older versions |
| All core tests fail with `OperationalError (2002)` or `(2003)` | MariaDB is not running: [Services with Docker](services.md) |
| `Can't connect to local server through socket ... mysqld.sock` right after `docker run` | MariaDB is still initializing; wait for `ready for connections` |
| `docker run` says the port is already allocated | Another MariaDB or Redis is listening on that port; stop it or reuse it |
| SortingHat tests fail before running anything | Docker is not running, or your user can't use it (`docker ps`) |
| A test fails only on the PR branch | The branch may predate a fix in `main`; test the merge ([Common workflow](workflow.md#5-does-it-still-merge-with-the-current-main)) |
| A test fails only on your machine | Check your Python version first; the CI tests 3.11 to 3.13 |
| core: `test_stop_consumer`, `test_clean_up_consumers`, `test_restore_consumers` fail on Python 3.14 | Python 3.14 starts processes with `forkserver` by default on Linux; it also fails on `main`. Use Python 3.13 |
| `refusing to fetch into branch ... checked out` | You are on the branch you fetch into; `git switch main` first |
| `rejected (non-fast-forward)` on fetch | The author rewrote the PR (rebase); fetch with `+` or `-f`, or into a new branch name |
