# Common workflow

These steps apply to every component. The component pages add what is
specific to each one: install extras, linter, test runner and services.

## 1. A fresh clone for each PR

```bash
cd ~/grimoirelab-testing
git clone https://github.com/chaoss/<repo>.git <short>-pr-<N>
cd <short>-pr-<N>
git fetch origin pull/<N>/head:pr-<N>
git switch pr-<N>
git log --oneline origin/main..pr-<N>      # only the PR's commits
git diff --stat origin/main...pr-<N>       # files the PR touches
```

`pull/<N>/head` is a ref GitHub keeps for every PR: you get the author's
branch without adding their fork as a remote.

## 2. Install like the CI

GrimoireLab 2.x is in development: the components depend on each other's
`main` branch on GitHub, not on releases from PyPI. That is what
`requirements_dev.txt` installs, and the CI runs it after `poetry install`:

```bash
poetry install
poetry run pip install -r requirements_dev.txt   # toolkit has no such file
```

Because of this, a `poetry.lock` that pins older versions of other components
is expected during development.

Poetry creates one virtualenv per folder, so every new clone needs its own
`poetry install`. The package itself is installed in editable mode:
`git switch` changes the code that runs, with no reinstall.

## 3. Lint, format and tests

Run exactly what the CI runs, in its order: lint, format check, tests. The
commands are on each component page. Run the whole suite once on the PR
branch; while you investigate, run a single test module or test case.

## 4. Do the new tests catch the problem?

A test added by a PR should fail without the fix. Run the PR's tests against
the code of `main`:

```bash
git switch --detach origin/main
git restore --source=pr-<N> -- <test files the PR changed>
git status --short                  # only those files, marked M
<run those tests>                   # expected: the new tests FAIL
git restore -- tests/               # undo
git switch pr-<N>
```

`git restore --source=<branch> -- <files>` copies files from another branch
without switching to it. If the new tests also pass on `main`, they don't test
the change: worth a comment.

## 5. Does it still merge with the current main?

A PR can be based on an old `main`. Check for conflicts, and run the tests on
the merged result if `main` moved a lot:

```bash
git fetch origin main
git merge-tree --write-tree --name-only origin/main pr-<N>   # lists conflicting files, if any
git switch -c pr-<N>-merged origin/main
git merge --no-edit pr-<N>
<run the tests>
git switch pr-<N>
```

If a test fails only on the PR branch and passes once merged, the branch
predates a fix in `main`: mention it and suggest a rebase.

## 6. Try the change with real data

Tests use small fixtures. Run the component on real input, once on `main` and
once on the PR branch, and compare the outputs. See
[Compare a branch with main](examples/compare-branches.md).

## 7. When the author updates the PR

```bash
git fetch origin main
git fetch -f origin pull/<N>/head:pr-<N>-v2     # a new name keeps the old head to compare
git range-diff origin/main...pr-<N> origin/main...pr-<N>-v2
```

`range-diff` pairs the commits of both versions: `=` means the commit is
identical (even if the base changed after a rebase), `!` means it changed,
`>` is a new commit. Re-test only what changed.

## 8. Read the code, not only the diff

- Open every function the new code calls that you don't know. Side effects
  live outside the diff.
- Look for sibling code that does the same thing (`grep -rn` the constant or
  the call) and compare. Two ways of doing the same thing deserve a question.
- Before saying "this is wrong", check whether `main` already did it that way
  (`git blame`). If so, ask instead of asserting.
- If the change can affect another component (event types, field names,
  constants), search the consumers in the other repositories. For example,
  grimoirelab-core reads the events Chronicler produces. See
  [Test a change in a dependent component](examples/cross-component.md).

## 9. Write the review

- Say what you tested and with which versions (Python, key libraries).
- Separate blocking problems, questions and suggestions.
- Put line comments inline (*Files changed*, `+` on the line) and send them
  together with *Start a review*.
- Problems you find that are unrelated to the PR go in a separate paragraph
  or a new issue.
