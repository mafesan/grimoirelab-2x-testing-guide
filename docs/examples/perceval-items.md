# Fetch items with Perceval

Perceval fetches **items**: one JSON document per commit, issue, message...
Each item has metadata added by Perceval and the original data under `data`.

From the [sandbox](sandbox.md) (or `poetry run` inside a Perceval clone):

```bash
mkdir -p ~/grimoirelab-testing/data && cd ~/grimoirelab-testing/data
perceval git https://github.com/chaoss/grimoirelab-toolkit \
  --git-path /tmp/toolkit.git --json-line > items.jsonl
wc -l items.jsonl          # one item per commit
```

- `--git-path` is where Perceval clones the repository. The next run reuses it.
- `--json-line` writes one item per line (JSON lines), the format the other
  tools and these examples use. Without it, Perceval writes indented JSON.
- Perceval's log goes to the standard error, so it doesn't mix with the items.

Look at one item:

```bash
head -1 items.jsonl | jq 'del(.data.files)'                 # metadata and commit, without the file list
jq -r '[.data.commit[0:8], .data.Author] | @tsv' items.jsonl | head
jq -r '.category, .backend_name' items.jsonl | sort | uniq -c
```

Useful fields: `uuid` (stable id of the item), `origin` (the repository),
`category` (`commit` for Git), `updated_on` (Unix time) and `data` (the commit
as Git reports it: `commit`, `Author`, `Commit`, `message`, `files`,
`parents`, `refs`).

Fetch only part of the history:

```bash
perceval git https://github.com/chaoss/grimoirelab-toolkit \
  --git-path /tmp/toolkit.git --from-date 2025-01-01 --json-line > items-2025.jsonl
```

Run `perceval git --help` for the rest of the options. Other backends
(`perceval github`, `perceval gitlab`...) work the same way but need an API
token for the service.
