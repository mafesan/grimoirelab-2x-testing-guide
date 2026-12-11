# Watch a real RQ worker

grimoirelab-core schedules its tasks with [RQ](https://python-rq.org/) on
Redis. Its unit tests use fakeredis, which is fast but doesn't run real
workers. When a PR changes how the scheduler finds running, stopped or
orphaned jobs, check RQ's real behaviour with `scripts/rq_worker_check.py`.

The script:

1. enqueues a long job and starts a real worker that picks it up, then shows
   the job status, the entries of the started registry and the job's
   executions;
2. kills the worker with `SIGKILL`, so it can't clean up, and waits until the
   execution's heartbeat expires.

Run it from the virtualenv of grimoirelab-core (it only needs `rq` and
`redis`), with Redis running ([Services with Docker](../services.md)):

```bash
cd ~/grimoirelab-testing/core
poetry run python $GUIDE/scripts/rq_worker_check.py
```

It uses Redis database 15 and empties it at the start and at the end: don't
point it (`--redis-url`) to a database with data.

Output with RQ 2.12 (ids shortened):

```text
== 1. A real worker is running the job ==
  job status:             JobStatus.STARTED
  started registry:       ['1b02979d-...:e144a7aa...']
  executions registered:  ['e144a7aa...']
  executions alive:       ['e144a7aa...']

== 2. The worker is killed with SIGKILL ==
  job status:             JobStatus.STARTED
  ...
Waiting up to 95s for the execution to expire...
After 65s:
  job status:             JobStatus.STARTED
  started registry:       ['1b02979d-...:e144a7aa...']
  executions registered:  ['e144a7aa...']
  executions alive:       []
```

What it shows:

- Since RQ 2.0 the started registry stores `<job id>:<execution id>`, not the
  bare job id. Code that looks up a job id in that registry has to take it
  into account.
- After the worker dies, RQ still reports the job as `started`. The way to
  know it is orphaned is that none of its executions is alive: each execution
  expires when its heartbeat stops (monitoring interval + 60 seconds).

Adapt the script to the case the PR handles: for example, call the
scheduler's maintenance function at each step and print what it decides.
