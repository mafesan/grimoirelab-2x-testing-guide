# grimoirelab-toolkit

Shared utilities (dates, URIs, credential managers). Every other component
depends on it, so a change here can break any of them.

| | |
|---|---|
| Repository | [chaoss/grimoirelab-toolkit](https://github.com/chaoss/grimoirelab-toolkit) |
| Services | none |
| Install | `poetry install -E hashicorp-manager` (an extra, not a group) |
| `requirements_dev.txt` | none: toolkit doesn't depend on other components |
| Lint / format | `poetry run ruff check` and `poetry run ruff format --check` |
| Tests | `cd tests && poetry run python run_tests.py; cd ..` |
| One test | `cd tests && poetry run python -m unittest test_datetime.TestStrToDatetime; cd ..` |

- Tests are run with `run_tests.py`: test files have no
  `if __name__ == "__main__"` block.
- To see whether a toolkit change breaks another component, install the PR
  branch into that component's clone and run its tests:
  [Test a change in a dependent component](../examples/cross-component.md).
- Release notes: only `.yml` files in `releases/unreleased/` are processed.
