# grimoirelab-core

The platform: scheduler (RQ on Redis), eventizers, consumers (archivists that
store events, identities that go to SortingHat), REST API and UI.

| | |
|---|---|
| Repository | [chaoss/grimoirelab-core](https://github.com/chaoss/grimoirelab-core) |
| Services | MariaDB on `127.0.0.1:3306`, root/root ([Services with Docker](../services.md)). Unit tests mock Redis with fakeredis |
| Install | `poetry install` + `poetry run pip install -r requirements_dev.txt` (toolkit, Perceval, SortingHat and Chronicler from `main`) |
| Lint / format | `poetry run ruff check` and `poetry run ruff format --check` |
| Tests | `poetry run pytest -q -p no:warnings tests/unit` |
| One test | `poetry run pytest -q tests/unit/scheduler/test_scheduler.py -k maintain` |
| UI (if touched) | `cd ui && yarn install && yarn lint && yarn format:check && yarn test:unit` |

- core uses **pytest**, not `run_tests.py`.
- `tests/integration` starts OpenSearch, MariaDB and Redis with testcontainers
  and is slow: run it only if the PR touches that area.
- If **all** tests fail, MariaDB is not running.
- `ERROR ... job failed` lines in the captured logs are expected: some tests
  make jobs fail on purpose.
- The test settings are in `config/settings/testing.py` (selected in
  `pytest.ini`).
- fakeredis doesn't run real workers. For scheduler changes that depend on how
  RQ tracks running jobs, see [Watch a real RQ worker](../examples/rq-worker.md).
- For Chronicler or SortingHat changes that core consumes, see
  [Test a change in a dependent component](../examples/cross-component.md).
