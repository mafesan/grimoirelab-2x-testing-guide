# Generate events with Chronicler

Chronicler turns each Perceval item into one or more **events**, in
[CloudEvents](https://cloudevents.io/) format. A Git commit becomes a commit
(or merge) event plus linked events for its author, committer, sign-offs and
each file it touched. Today Chronicler has an eventizer for `git`.

## From the command line

With the items of [Fetch items with Perceval](perceval-items.md):

```bash
chronicler git --input items.jsonl --json-line > events.jsonl
wc -l events.jsonl
```

Or in one pipe, without an intermediate file (Chronicler reads the standard
input by default):

```bash
perceval git https://github.com/chaoss/grimoirelab-toolkit \
  --git-path /tmp/toolkit.git --json-line 2>/dev/null \
  | chronicler git --json-line > events.jsonl
```

## From Python

`scripts/generate_events.py` uses Perceval and Chronicler as libraries and
prints a summary by event type:

```bash
python3 $GUIDE/scripts/generate_events.py https://github.com/chaoss/grimoirelab-toolkit \
  --git-path /tmp/toolkit.git --output events.jsonl
```

```text
Perceval items: 279
Events: 1516 written to events.jsonl
     450  org.grimoirelab.events.commit.file.modified
     279  org.grimoirelab.events.commit.authored_by
     279  org.grimoirelab.events.commit.committed_by
     220  org.grimoirelab.events.commit
     138  org.grimoirelab.events.commit.file.added
      62  org.grimoirelab.events.commit.signed_off_by
      59  org.grimoirelab.events.commit.merge
      15  org.grimoirelab.events.commit.file.deleted
      14  org.grimoirelab.events.commit.file.replaced
```

The numbers depend on when you run it. The core of the script is:

```python
import cloudevents.conversion
from chronicler.eventizer import eventize
from perceval.backends.core.git import Git

items = Git(uri="https://github.com/chaoss/grimoirelab-toolkit",
            gitpath="/tmp/toolkit.git").fetch()
for event in eventize("git", items):          # "git" is the eventizer's name
    print(cloudevents.conversion.to_dict(event))
```

The command line and the library produce the same events: you can check it
with [`compare_events.py`](compare-branches.md).

## What an event looks like

```json
{
  "specversion": "1.0",
  "id": "18eeb15f727a2f21a0482043f52439bae3422a76",
  "type": "org.grimoirelab.events.commit.authored_by",
  "source": "https://github.com/chaoss/grimoirelab-toolkit",
  "datasource": "git",
  "time": 1494584478.0,
  "linkedevent": "4b2770076287500a054aa77099da043874ae7fb4",
  "data": {
    "name": "...", "email": "...", "username": null,
    "role": "authored_by", "uuid": "75fc28ef..."
  }
}
```

- `id` is derived from the item, so the same input gives the same ids.
- `linkedevent` points to the commit event that the identity or file event
  belongs to.
- `data` depends on the type: the commit event keeps the commit fields
  (`commit`, `author`, `committer`, `message`, `files`, `parents`, `refs`...);
  file events have `filename`, `added_lines`, `deleted_lines`...; identity
  events have `name`, `email`, `username` and `role`.

Continue with [Explore events with jq](explore-events.md).
