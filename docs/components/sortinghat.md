# SortingHat

Identities service: merges the identities of a person across data sources
(Django, GraphQL API and a web UI).

| | |
|---|---|
| Repository | [chaoss/grimoirelab-sortinghat](https://github.com/chaoss/grimoirelab-sortinghat) |
| Services | Docker running: the tests start their own MariaDB with testcontainers |
| Install | `poetry install` + `poetry run pip install -r requirements_dev.txt` |
| Lint | `poetry run flake8` |
| Tests | `poetry run python manage.py test --settings=config.settings.config_testing` |
| Multi-tenant tests | `poetry run python manage.py test --settings=config.settings.config_testing_tenant` |
| One test module | `poetry run python manage.py test --settings=config.settings.config_testing tests.test_api` |
| UI (if touched) | `cd ui && yarn install && yarn lint && yarn test:unit` |

- The two settings run different sets of tests (normal and multi-tenant); the
  CI runs both.
- The first run downloads the MariaDB image, so it takes longer.
- To try the server by hand, start MariaDB as in
  [Services with Docker](../services.md) and follow the integration job of the
  CI: `sortinghat-admin --config sortinghat.config.settings setup`, then
  `sortinghatd --config sortinghat.config.settings --dev`.
