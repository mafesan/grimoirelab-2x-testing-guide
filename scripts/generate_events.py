# SPDX-License-Identifier: GPL-3.0-or-later
"""Fetch the commits of a Git repository with Perceval and turn them
into GrimoireLab events with Chronicler, using both as libraries.

Usage:
    python generate_events.py <repository URL> [--git-path PATH] [--output FILE]

Example:
    python generate_events.py https://github.com/chaoss/grimoirelab-toolkit \
        --git-path /tmp/toolkit.git --output events.jsonl

It prints how many items and events were produced, and how many events
of each type. The output file has one CloudEvent per line (JSON lines),
the same format as `chronicler git --json-line`.
"""

import argparse
import collections
import json

import cloudevents.conversion
from chronicler.eventizer import eventize
from perceval.backends.core.git import Git


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("uri", help="URL of the Git repository")
    parser.add_argument("--git-path", default=None, help="where Perceval keeps its clone")
    parser.add_argument("--output", default="events.jsonl", help="JSON lines file for the events")
    args = parser.parse_args()

    git_path = args.git_path or f"/tmp/{args.uri.rstrip('/').rsplit('/', 1)[-1]}.git"

    # 1. Raw items with Perceval
    items = list(Git(uri=args.uri, gitpath=git_path).fetch())
    print(f"Perceval items: {len(items)}")

    # 2. Events with Chronicler ("git" is the name of the eventizer)
    types = collections.Counter()
    with open(args.output, "w") as f:
        for event in eventize("git", items):
            data = cloudevents.conversion.to_dict(event)
            types[data["type"]] += 1
            f.write(json.dumps(data, sort_keys=True) + "\n")

    print(f"Events: {sum(types.values())} written to {args.output}")
    for event_type, n in types.most_common():
        print(f"{n:8}  {event_type}")


if __name__ == "__main__":
    main()
