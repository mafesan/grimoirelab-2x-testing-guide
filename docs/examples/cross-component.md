# Test a change in a dependent component

GrimoireLab components depend on each other:

```text
toolkit  <-  Perceval  <-  grimoirelab-core
toolkit  <-  Chronicler  <-  grimoirelab-core
toolkit  <-  SortingHat  <-  grimoirelab-core
```

A PR in a component lower in the chain can break the ones above it, and their
CI won't notice until the PR is merged. To check it before, install the PR
branch into the virtualenv of the dependent component and run its tests.

Example: a Chronicler PR, checked against grimoirelab-core.

```bash
cd ~/grimoirelab-testing
# 1. Clone of the PR, as in the common workflow
git clone https://github.com/chaoss/grimoirelab-chronicler.git chronicler-pr-<N>
git -C chronicler-pr-<N> fetch origin pull/<N>/head:pr-<N>
git -C chronicler-pr-<N> switch pr-<N>

# 2. grimoirelab-core, installed like its CI
git clone https://github.com/chaoss/grimoirelab-core.git core
cd core
poetry install
poetry run pip install -r requirements_dev.txt

# 3. Replace Chronicler in core's virtualenv with the PR branch (editable)
poetry run pip install --no-deps -e ../chronicler-pr-<N>
poetry run pip show grimoirelab-chronicler | grep -i location   # should point to the PR clone

# 4. Run core's tests (MariaDB must be running, see "Services with Docker")
poetry run pytest -q -p no:warnings tests/unit
```

Compare with the result on Chronicler `main`: switch the PR clone to `main`
(`git -C ../chronicler-pr-<N> switch main`), run the tests again, and look
only at the tests whose result changes.

Before running anything, search the dependent component for what the PR
renames or removes:

```bash
grep -rn "<old constant or event type>" --include=*.py .
```

When you are done, put back the version from GitHub:

```bash
poetry run pip install --force-reinstall --no-deps -r requirements_dev.txt
```

The same steps work for toolkit (against Perceval, Chronicler, SortingHat or
core), Perceval (against core) and SortingHat (against core).
