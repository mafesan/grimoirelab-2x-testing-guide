# Getting started

The commands in this guide assume Linux (they also work on macOS with small
changes) and a terminal with Bash.

## Tools

| Tool | Why | Check |
|---|---|---|
| Git | clone repositories and fetch PRs | `git --version` |
| Python 3.11, 3.12 or 3.13 | the versions the CI tests | `python3 --version` |
| [Poetry](https://python-poetry.org/docs/#installation) | each component is a Poetry project | `poetry --version` |
| Docker | MariaDB and Redis for core; SortingHat tests | `docker run --rm hello-world` |
| jq (optional) | explore JSON lines in the examples | `jq --version` |
| Node.js and Yarn (optional) | only for PRs that touch a UI (core, SortingHat) | `yarn --version` |

Install Poetry with `pipx install poetry` (or the official installer).

!!! warning "Python version"
    The CI tests Python 3.11 to 3.13. Newer versions are not officially
    supported yet and some tests can fail for reasons unrelated to the PR
    (see [Troubleshooting](troubleshooting.md)). If your system Python is newer,
    tell Poetry which interpreter to use in each clone:
    `poetry env use python3.13`.

## Poetry and the system keyring

On some Linux desktops `poetry install` fails with
`SecretServiceNotAvailableException` or `PoetryKeyringError`, because Poetry
asks the system keyring and it doesn't answer. Disable it once:

```bash
poetry config keyring.enabled false
# or only for the current terminal:
export PYTHON_KEYRING_BACKEND=keyring.backends.null.Keyring
```

## A folder for test clones

Keep the clones you use to test PRs apart from the ones you develop in, so a
test never touches your work:

```bash
mkdir -p ~/grimoirelab-testing
```

## This guide's scripts

Some commands use the scripts in the `scripts/` folder
of this guide's repository. Clone it and set a variable once per terminal:

```bash
git clone <URL of this guide's repository> ~/grimoirelab-2x-testing-guide
export GUIDE=~/grimoirelab-2x-testing-guide
```

The scripts are:

| Script | What it does | Example |
|---|---|---|
| `generate_events.py` | Perceval + Chronicler as libraries: repository URL → events | [Generate events](examples/chronicler-events.md) |
| `compare_events.py` | Compares two event files produced from the same items | [Compare a branch with main](examples/compare-branches.md) |
| `rq_worker_check.py` | Shows how a real RQ worker records a running job | [Watch a real RQ worker](examples/rq-worker.md) |
