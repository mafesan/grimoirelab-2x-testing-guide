# Compare a branch with main

When a PR changes what a component produces, run it on the **same input** on
`main` and on the PR branch and compare the outputs. Tests only cover the
cases their author thought of; real data covers the rest.

## Chronicler events

1. Produce the items once (in the [sandbox](sandbox.md)):

    ```bash
    perceval git https://github.com/chaoss/grimoirelab-toolkit \
      --git-path /tmp/toolkit.git --json-line > /tmp/items.jsonl
    ```

2. Produce events with both versions, in the clone of the PR
   ([Common workflow](../workflow.md)):

    ```bash
    git switch main
    poetry run chronicler git --input /tmp/items.jsonl --json-line > /tmp/events-main.jsonl
    git switch pr-<N>
    poetry run chronicler git --input /tmp/items.jsonl --json-line > /tmp/events-pr.jsonl
    ```

3. Compare them:

    ```bash
    python3 $GUIDE/scripts/compare_events.py /tmp/events-main.jsonl /tmp/events-pr.jsonl
    ```

`compare_events.py` pairs the events by `id` and reports:

1. how many events each file has, and ids found in only one of them;
2. how event types map from the first file to the second (renamed types show
   as `old -> new`);
3. CloudEvent attributes (outside `data`) added or removed;
4. keys of `data` added or removed, by event type;
5. values that changed, with one example each.

Example: a branch that renames `message` to `msg` in commit events, adds an
attribute `newattr`, and turns `added_lines` into a number:

```text
== 3. CloudEvent attributes (outside 'data') ==
    1296 events | added: [] | removed: []
     220 events | added: ['newattr'] | removed: []

== 4. Keys of 'data' added or removed, by type (second file) ==
org.grimoirelab.events.commit
     220 events | added: ['msg'] | removed: ['message']

== 5. Changed values (keys present in both) ==
     450  org.grimoirelab.events.commit.file.modified / added_lines   e.g. b7741cfc...: '2' -> 2
```

Each of those lines is a question for the review: is the change intended, and
does any consumer (grimoirelab-core, dashboards) read the old name or type?

## Perceval items

Items carry fetch metadata that changes on every run (`timestamp`,
`perceval_version`...), so compare only `data`, paired by `uuid`:

```bash
git switch main
poetry run perceval git https://github.com/chaoss/grimoirelab-toolkit \
  --git-path /tmp/toolkit.git --json-line > /tmp/items-main.jsonl
git switch pr-<N>
poetry run perceval git https://github.com/chaoss/grimoirelab-toolkit \
  --git-path /tmp/toolkit.git --json-line > /tmp/items-pr.jsonl

diff <(jq -c '{uuid, data}' /tmp/items-main.jsonl | sort) \
     <(jq -c '{uuid, data}' /tmp/items-pr.jsonl | sort) | head
```

To look at one record in detail:

```bash
diff <(jq --sort-keys 'select(.data.commit | startswith("<hash>"))' /tmp/items-main.jsonl) \
     <(jq --sort-keys 'select(.data.commit | startswith("<hash>"))' /tmp/items-pr.jsonl)
```

## Any command

The pattern is the same for any command whose output you can save:

```bash
git switch main   && poetry run <command> > /tmp/before.out
git switch pr-<N> && poetry run <command> > /tmp/after.out
diff /tmp/before.out /tmp/after.out
```

Editable installs make this work: `git switch` changes the code that runs.
