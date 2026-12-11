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

In the repository settings, go to *Pages* and set *Source* to
*GitHub Actions*. Every push to `main` builds and deploys the site.

## Contributing

Corrections and new examples are welcome: open an issue or a pull request.
Sign off your commits (`git commit -s`).

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).
