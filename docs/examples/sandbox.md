# Sandbox environment

A plain virtualenv with toolkit, Perceval and Chronicler installed from `main`
on GitHub. Use it to produce test data (items, events) independently of the
clone of the PR you are testing.

```bash
python3 -m venv ~/grimoirelab-testing/sandbox
source ~/grimoirelab-testing/sandbox/bin/activate
pip install \
  "git+https://github.com/chaoss/grimoirelab-toolkit.git" \
  "git+https://github.com/chaoss/grimoirelab-perceval.git" \
  "git+https://github.com/chaoss/grimoirelab-chronicler.git"
perceval --help | head -3
chronicler --help | head -3
```

Install the three packages in one command, so pip takes all of them from
GitHub and doesn't mix them with older releases from PyPI.

To update it later, run the same `pip install` with `--force-reinstall`.
Leave it with `deactivate`.

!!! tip
    To produce data with a **PR branch** instead of `main`, use the
    virtualenv of that PR's clone (`poetry run ...` inside it), or install the
    branch into the sandbox: `pip install -e ~/grimoirelab-testing/<short>-pr-<N>`.
