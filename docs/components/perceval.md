# Perceval

Fetches raw **items** from data sources (Git, GitHub, GitLab, mailing lists
and more).

| | |
|---|---|
| Repository | [chaoss/grimoirelab-perceval](https://github.com/chaoss/grimoirelab-perceval) |
| Services | none; `git` installed on the system |
| Install | `poetry install` + `poetry run pip install -r requirements_dev.txt` |
| Lint | `poetry run flake8` |
| Tests | `cd tests && poetry run python run_tests.py; cd ..` |
| One test | `cd tests && poetry run python -m unittest test_git.TestGitBackend; cd ..` |

The most useful manual check for a backend change is to fetch a real
repository on `main` and on the PR branch and compare the items:

```bash
poetry run perceval git https://github.com/chaoss/grimoirelab-toolkit \
  --git-path /tmp/toolkit.git --json-line > /tmp/items-pr.jsonl
```

See [Fetch items with Perceval](../examples/perceval-items.md) and
[Compare a branch with main](../examples/compare-branches.md).

- `--git-path` is where Perceval keeps its clone. `--latest-items` only fetches
  what is new since the previous run, using that clone as "before".
- For behaviours that depend on how a repository's history changes
  (force-pushes, deleted branches, tags), create a throwaway test repository of
  your own that you can rewrite freely. Never rewrite an upstream repository or
  someone else's.
- Backends of hosted services (GitHub, GitLab...) need an API token
  (`--api-token`) and have rate limits: use a small repository.
