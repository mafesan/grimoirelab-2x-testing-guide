# Explore events with jq

[jq](https://jqlang.org/) filters JSON lines from the command line. These
examples use the `events.jsonl` of
[Generate events with Chronicler](chronicler-events.md).

How many events of each type:

```bash
jq -r .type events.jsonl | sort | uniq -c | sort -rn
```

One event of a type, pretty-printed:

```bash
jq 'select(.type == "org.grimoirelab.events.commit.file.modified")' events.jsonl | head -30
```

Commits and the number of files each one touched:

```bash
jq -c 'select(.type == "org.grimoirelab.events.commit")
       | {commit: .data.commit[0:8], files: (.data.files | length)}' events.jsonl | head
```

Every event linked to one commit event (its author, committer, sign-offs and
files):

```bash
ID=$(jq -r 'select(.type == "org.grimoirelab.events.commit") | .id' events.jsonl | head -1)
jq -c --arg id "$ID" 'select(.linkedevent == $id) | [.type, .data.filename // .data.name]' events.jsonl
```

Number of commits by author, and the most changed files:

```bash
jq -r 'select(.type | endswith("authored_by")) | .data.name' events.jsonl | sort | uniq -c | sort -rn | head
jq -r 'select(.type | contains(".file.")) | .data.filename' events.jsonl | sort | uniq -c | sort -rn | head
```

Events by year (`time` is a Unix timestamp):

```bash
jq -r '.time | todate | .[0:4]' events.jsonl | sort | uniq -c
```

The keys of `data` for each event type, useful to spot a renamed field:

```bash
jq -r '[.type, (.data | keys | join(","))] | @tsv' events.jsonl | sort -u
```
