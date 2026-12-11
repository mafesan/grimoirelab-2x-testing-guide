# Chronicler

Turns Perceval items into GrimoireLab **events** (CloudEvents). It reads items
from a file or from the standard input.

| | |
|---|---|
| Repository | [chaoss/grimoirelab-chronicler](https://github.com/chaoss/grimoirelab-chronicler) |
| Services | none |
| Install | `poetry install` + `poetry run pip install -r requirements_dev.txt` |
| Lint / format | `poetry run ruff check` and `poetry run ruff format --check` |
| Tests | `cd tests && poetry run python run_tests.py; cd ..` |
| One test | `cd tests && poetry run python -m unittest test_git.TestGitEventizer; cd ..` |

Chronicler doesn't depend on Perceval, so Perceval is not in its virtualenv.
Produce the items once with any Perceval (for example in the
[sandbox](../examples/sandbox.md)) and feed the same file to Chronicler on
`main` and on the PR branch:

```bash
git switch main
poetry run chronicler git --input /tmp/items.jsonl --json-line > /tmp/events-main.jsonl
git switch pr-<N>
poetry run chronicler git --input /tmp/items.jsonl --json-line > /tmp/events-pr.jsonl
python3 $GUIDE/scripts/compare_events.py /tmp/events-main.jsonl /tmp/events-pr.jsonl
```

- Event ids are derived from the input items, so events produced from the same
  items can be paired by id.
- Any change to event types, field names or constants can break
  **grimoirelab-core**, which consumes the events. Search core for what the PR
  renames or removes, and run core's tests with Chronicler from the PR branch:
  [Test a change in a dependent component](../examples/cross-component.md).
- Examples: [Generate events](../examples/chronicler-events.md),
  [Explore events with jq](../examples/explore-events.md).
