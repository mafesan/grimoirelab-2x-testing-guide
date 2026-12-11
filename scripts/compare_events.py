# SPDX-License-Identifier: GPL-3.0-or-later
"""Compare two files of GrimoireLab events produced from the same input.

Usage:
    python compare_events.py events-main.jsonl events-pr.jsonl

Typical use: generate events from the SAME Perceval items with Chronicler
on `main` and on a PR branch, then compare them. Event ids are derived
from the input items, so events of both files can be paired by id.

The report shows:
  1. how many events each file has and which ids appear in only one of them;
  2. how event types map from the first file to the second;
  3. CloudEvent attributes (outside `data`) added or removed;
  4. keys of `data` added or removed, by event type;
  5. values that changed for keys present in both files.
"""

import collections
import json
import sys


def load(path):
    with open(path) as f:
        return {event["id"]: event for event in map(json.loads, f)}


def attributes(event):
    return set(event) - {"data"}


def main(path_a, path_b):
    a, b = load(path_a), load(path_b)
    common = a.keys() & b.keys()

    print("== 1. Events ==")
    print(f"{path_a}: {len(a)}   {path_b}: {len(b)}")
    print(f"only in the first: {len(a.keys() - b.keys())}   only in the second: {len(b.keys() - a.keys())}")

    print("\n== 2. Types (first -> second) ==")
    types = collections.Counter((a[i]["type"], b[i]["type"]) for i in common)
    for (type_a, type_b), n in sorted(types.items()):
        print(f"{n:8}  {type_a}" if type_a == type_b else f"{n:8}  {type_a} -> {type_b}")

    print("\n== 3. CloudEvent attributes (outside 'data') ==")
    attrs = collections.Counter(
        (tuple(sorted(attributes(b[i]) - attributes(a[i]))), tuple(sorted(attributes(a[i]) - attributes(b[i]))))
        for i in common
    )
    for (added, removed), n in attrs.items():
        print(f"{n:8} events | added: {list(added)} | removed: {list(removed)}")

    print("\n== 4. Keys of 'data' added or removed, by type (second file) ==")
    keys = collections.defaultdict(collections.Counter)
    for i in common:
        data_a, data_b = a[i].get("data") or {}, b[i].get("data") or {}
        added = tuple(sorted(data_b.keys() - data_a.keys()))
        removed = tuple(sorted(data_a.keys() - data_b.keys()))
        if added or removed:
            keys[b[i]["type"]][(added, removed)] += 1
    if not keys:
        print("none")
    for event_type, changes in sorted(keys.items()):
        for (added, removed), n in changes.items():
            print(f"{event_type}\n{n:8} events | added: {list(added)} | removed: {list(removed)}")

    print("\n== 5. Changed values (keys present in both) ==")
    changed = collections.Counter()
    examples = {}
    for i in common:
        data_a, data_b = a[i].get("data") or {}, b[i].get("data") or {}
        for key in data_a.keys() & data_b.keys():
            if data_a[key] != data_b[key]:
                changed[(b[i]["type"], key)] += 1
                examples.setdefault((b[i]["type"], key), (i, data_a[key], data_b[key]))
    if not changed:
        print("none")
    for (event_type, key), n in changed.most_common():
        event_id, old, new = examples[(event_type, key)]
        print(f"{n:8}  {event_type} / {key}   e.g. {event_id}: {old!r} -> {new!r}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
