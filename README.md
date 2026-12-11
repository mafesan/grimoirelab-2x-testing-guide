# GrimoireLab 2.x Testing Guide

A practical guide to check out, test and review pull requests of the
[GrimoireLab](https://chaoss.github.io/grimoirelab/) 2.x components
(toolkit, Perceval, Chronicler, SortingHat and grimoirelab-core) on your own
machine, with examples to produce items and events and compare a branch with
`main`.

This is an unofficial community guide, not affiliated with CHAOSS.

## Contents

- `docs/`: the guide, built with [MkDocs](https://www.mkdocs.org/) and
  [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/).
- `scripts/`: helper scripts used in the examples:
  - `generate_events.py`: fetch a Git repository with Perceval and produce
    events with Chronicler, as libraries.
  - `compare_events.py`: compare two event files produced from the same items.
  - `rq_worker_check.py`: watch how a real RQ worker records a running job.
- `.github/workflows/docs.yml`: builds the site and deploys it to GitHub Pages.

## Build the site locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve          # http://127.0.0.1:8000, reloads on every change
mkdocs build --strict # what the CI runs
```

## Publish on GitHub Pages

The site is deployed at
<https://mafesan.github.io/grimoirelab-2x-testing-guide/>.

The workflow `.github/workflows/docs.yml` builds the site with
`mkdocs build --strict` on every push and pull request, and deploys it to
GitHub Pages on every push to `main`. To publish your own copy (for example,
from a fork):

1. Create an empty public repository on GitHub (GitHub Pages on the free plan
   needs a public repository).
2. Push the guide to its `main` branch:

    ```bash
    git init -b main
    git add .
    git commit -s -m "Initial version of the guide"
    git remote add origin git@github.com:<user>/grimoirelab-2x-testing-guide.git
    git push -u origin main
    ```

3. In the repository, go to *Settings* > *Pages* > *Build and deployment* and
   set *Source* to *GitHub Actions*. If the first run of the workflow failed
   because Pages was not enabled yet, re-run it from *Actions* > *docs* >
   *Re-run jobs*.
4. After a couple of minutes the site is available at
   `https://<user>.github.io/grimoirelab-2x-testing-guide/`. Set that address
   as `site_url` in `mkdocs.yml`.

## Contributing

Corrections and new examples are welcome: open an issue or a pull request.
Sign off your commits (`git commit -s`).

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).
