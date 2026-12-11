# GrimoireLab 2.x Testing Guide

A practical guide to check out, test and review pull requests (PRs) of the
[GrimoireLab](https://chaoss.github.io/grimoirelab/) 2.x components on your
own machine, the way their continuous integration (CI) does, plus examples to
see what a change does with real data.

!!! note "Unofficial guide"
    This is a community guide, not official CHAOSS documentation. Each
    repository's CI (`.github/workflows/tests.yml`) is the source of truth: if
    a step here stops working, check what the CI does now, and please open an
    issue or a PR in this guide.

## How to use it

1. [Getting started](getting-started.md): tools to install once.
2. [Common workflow](workflow.md): the steps that apply to every component.
3. The page of the component the PR belongs to (table below).
4. [Examples](examples/index.md): generate items and events, compare a branch
   with `main`, test a change in a component that depends on it.

Conventions: `<repo>` is the GitHub repository name (for example
`grimoirelab-perceval`), `<N>` is the PR number, `<short>` is a short name of
your choice for the clone (for example `perceval`).

## Components

| Component | What it does | Linter | Test runner | Needs |
|---|---|---|---|---|
| [toolkit](components/toolkit.md) | Shared utilities | ruff | `run_tests.py` | nothing |
| [Perceval](components/perceval.md) | Fetches items from data sources | flake8 | `run_tests.py` | `git` |
| [Chronicler](components/chronicler.md) | Turns items into events | ruff | `run_tests.py` | nothing |
| [SortingHat](components/sortinghat.md) | Identities service | flake8 | `manage.py test` | Docker |
| [grimoirelab-core](components/core.md) | Platform: scheduler, consumers, API | ruff | pytest | MariaDB |

The data flows in this order: Perceval fetches **items**, Chronicler turns
them into **events**, and grimoirelab-core schedules the fetching, stores the
events and sends identities to SortingHat.

Last checked against the repositories: December 2026.
