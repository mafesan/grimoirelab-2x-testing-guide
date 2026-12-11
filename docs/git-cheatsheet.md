# Git cheat sheet

Commands that come up when you test PRs and send your own to the GrimoireLab
repositories. `upstream` is `chaoss/<repo>`, `origin` is your fork
(`<your-user>/<repo>`). Replace `<repo>`, `<branch>` and `<N>` (PR number).

## 1. One-time setup for contributing

```bash
# Clone your fork and add the official repository as "upstream"
git clone https://github.com/<your-user>/<repo>.git
cd <repo>
git remote add upstream https://github.com/chaoss/<repo>.git
git remote -v                     # origin = your fork (write), upstream = chaoss (read)

# Release notes tool (changelog, semverup, notes, publish)
pipx install release-tools
```

## 2. Opening a PR

```bash
# Bring your main up to date with upstream
git fetch upstream
git switch main
git merge --ff-only upstream/main   # fails if your main has commits of its own: stop and look
git push origin main                # optional: keep your fork's main in sync

# New branch from the updated main
git switch -c <branch>
poetry install

# Tests first: write the test, see it fail, fix the code, see it pass
cd tests && poetry run python run_tests.py; cd ..

# Style, as the CI checks it (see each component page)
poetry run ruff check && poetry run ruff format --check     # or: poetry run flake8

# Release note (required when the PR changes the package)
changelog -t "Title of the change" -c fixed      # opens $EDITOR; --dry-run only prints it
#   creates releases/unreleased/<title-with-dashes>.yml

# Commit: one logical change per commit, signed off
git add <files> releases/unreleased/<note>.yml
git diff --staged
git commit -s                     # -s adds Signed-off-by (Developer Certificate of Origin)

# Push, naming remote and branch explicitly, and open the PR from the link Git prints
git push -u origin <branch>
```

Commit message style:

```text
[module] Imperative title, under ~72 characters

Why: what was wrong and why it matters. Then what the commit does.
```

Release note categories: `added`, `fixed`, `changed`, `deprecated`,
`removed`, `security`, `performance`, `dependency`, `other`. Only `.yml`
files are processed.

Splitting a change into several commits: `git add -p <file>` stages hunk by
hunk (`y`, `n`, `s` to split, `e` to edit). It works by whole lines.

## 3. Updating your PR after a review

```bash
# Option A: new commits on top
git add <files> && git commit -s
git push origin <branch>

# Option B: fold the fix into an earlier commit
git commit -s --fixup=<hash-of-the-commit-to-fix>
git rebase -i --autosquash upstream/main

# upstream/main moved: rebase on it
git fetch upstream
git rebase upstream/main          # solve conflicts, git add, git rebase --continue

# After any rebase, push safely
git push --force-with-lease origin <branch>
```

- `--force-with-lease` refuses to push if the remote branch changed since you
  last fetched it (for example, a suggestion accepted on GitHub). `--force`
  would overwrite it.
- Write the remote and the branch in every push; a bare `git push` depends on
  the tracking configuration. `git branch -vv` shows it.
- Never force-push to upstream repositories or to other people's branches.
- Before a risky rebase: `git branch backup-<branch>`; to go back:
  `git reset --hard backup-<branch>`.
- Check before pushing: `git log --oneline upstream/main..HEAD` (only your
  commits?) and `git diff --stat upstream/main...HEAD` (only your files?).

## 4. Reviewing someone else's PR

```bash
git fetch upstream pull/<N>/head:pr-<N>      # in a clone of chaoss/<repo>, use "origin"
git log --oneline main..pr-<N>               # commits of the PR (two dots)
git diff --stat main...pr-<N>                # changes since it branched (three dots)

# Does it merge cleanly with the current main?
git fetch upstream
git merge-tree --write-tree --name-only upstream/main pr-<N>

# The author rewrote the PR: update your copy and see what changed
git switch main
git fetch upstream +pull/<N>/head:pr-<N>-v2  # "+" accepts rewritten history
git range-diff upstream/main...pr-<N> upstream/main...pr-<N>-v2
```

Find the PR that introduced a commit:
`git ls-remote https://github.com/chaoss/<repo> 'refs/pull/*/head' | grep <hash>`.

## 5. Looking around

| Command | What it shows |
|---|---|
| `git status` | branch, staged / unstaged / untracked files |
| `git diff` / `git diff --staged` | unstaged changes / what the next commit contains |
| `git log --oneline --graph -10` | recent history and where branches split |
| `git log --oneline A..B` | commits in B that are not in A |
| `git diff A...B` | changes of B since it split from A |
| `git show <branch>:<path>` | a file as it is in another branch, without switching |
| `git restore --source=<branch> -- <path>` | copy a file from another branch |
| `git branch -vv` | local branches and the remote branch each one tracks |

## 6. Common errors

| Error | Cause | Fix |
|---|---|---|
| `rejected (non-fast-forward)` on push or fetch | history was rewritten (rebase) | push: `--force-with-lease`; fetch: `+` before the refspec |
| `refusing to fetch into branch ... checked out` | fetching into the branch you are on | `git switch main` first |
| `merge --ff-only` fails | your main has commits that are not upstream | `git log upstream/main..main`; don't force |
| CI fails on a missing release note | the PR changes the package without a note | `changelog`, then commit the `.yml` |
| CI fails on DCO / sign-off | a commit without `Signed-off-by` | `git rebase --signoff upstream/main`, then push with `--force-with-lease` |
