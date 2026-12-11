# SPDX-License-Identifier: GPL-3.0-or-later
"""Watch how a real RQ worker records a running job, and what is left
behind when the worker dies without cleaning up.

Unit tests of grimoirelab-core use fakeredis, which doesn't run real
workers. Use this script when a change in the scheduler depends on how
RQ tracks running jobs (started registry, executions, heartbeats).

Steps:
  1. Enqueue a long job and start a real worker that picks it up.
     Show the job status, the started registry entries and the
     executions of the job (each one has a heartbeat with a TTL).
  2. Kill the worker with SIGKILL, so it can't clean up. RQ still
     reports the job as "started", but its execution stops sending
     heartbeats and expires after the TTL.

Requirements: a local Redis server and a virtualenv with `rq` and
`redis` (for example, the one of grimoirelab-core). Run it with:

    poetry run python rq_worker_check.py [--redis-url URL]

It uses the Redis database 15 by default and flushes it at the start
and at the end: don't point it to a database with data.
"""

import argparse
import os
import signal
import subprocess
import sys
import time

import redis
import rq
import rq.executions

QUEUE = "rq-worker-check"
MONITORING_INTERVAL = 5  # seconds; RQ keeps an execution alive for interval + 60


def alive_executions(job):
    """Executions of the job whose heartbeat has not expired."""
    alive = []
    for execution_id in job.execution_registry.get_execution_ids():
        try:
            rq.executions.Execution.fetch(execution_id, job.id, job.connection)
        except ValueError:
            continue  # the execution key expired
        alive.append(execution_id)
    return alive


def show(job, connection):
    print("  job status:            ", job.get_status(refresh=True))
    print("  started registry:      ", [e.decode() for e in connection.zrange(job.started_job_registry.key, 0, -1)])
    print("  executions registered: ", job.execution_registry.get_execution_ids())
    print("  executions alive:      ", alive_executions(job))


def wait_for(predicate, timeout, step=1):
    start = time.time()
    while time.time() - start < timeout:
        if predicate():
            return True
        time.sleep(step)
    return False


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--redis-url", default="redis://localhost:6379/15")
    args = parser.parse_args()

    connection = redis.Redis.from_url(args.redis_url)
    connection.ping()
    connection.flushdb()
    print(f"rq {rq.__version__}, Redis at {args.redis_url}")

    queue = rq.Queue(QUEUE, connection=connection)
    job = queue.enqueue("time.sleep", 600, job_timeout=900)
    print(f"Job enqueued: {job.id}")

    worker_code = (
        "import redis, rq;"
        f"c = redis.Redis.from_url({args.redis_url!r});"
        f"rq.Worker([{QUEUE!r}], connection=c,"
        f" job_monitoring_interval={MONITORING_INTERVAL}).work(burst=True)"
    )
    worker = subprocess.Popen(
        [sys.executable, "-c", worker_code],
        start_new_session=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    try:
        if not wait_for(lambda: job.get_status(refresh=True) == "started", timeout=30):
            sys.exit("The worker didn't start the job")
        time.sleep(1)

        print("\n== 1. A real worker is running the job ==")
        show(job, connection)

        print("\n== 2. The worker is killed with SIGKILL ==")
        os.killpg(worker.pid, signal.SIGKILL)
        worker.wait()
        show(job, connection)

        ttl = MONITORING_INTERVAL + 60
        print(f"\nWaiting up to {ttl + 30}s for the execution to expire...")
        t0 = time.time()
        expired = wait_for(lambda: not alive_executions(job), timeout=ttl + 30, step=5)
        print(f"After {time.time() - t0:.0f}s:")
        show(job, connection)
        if not expired:
            print("  The execution didn't expire in time (unexpected)")
    finally:
        if worker.poll() is None:
            os.killpg(worker.pid, signal.SIGKILL)
        connection.flushdb()


if __name__ == "__main__":
    main()
