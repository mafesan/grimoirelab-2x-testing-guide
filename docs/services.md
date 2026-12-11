# Services with Docker

grimoirelab-core needs MariaDB for its tests, and Redis to run real workers.
Run them in containers, as the CI does: nothing is installed on your system
and cleaning up is one command.

```bash
# MariaDB (user root, password root, on 127.0.0.1:3306), as in the CI
docker run -d --name mariadb-grimoirelab -e MYSQL_ROOT_PASSWORD=root \
  -p 127.0.0.1:3306:3306 mariadb:11.8
docker logs -f mariadb-grimoirelab     # wait for "ready for connections" (it appears twice), then Ctrl+C
docker exec mariadb-grimoirelab mariadb -uroot -proot -e "SELECT VERSION();"

# Redis (only for checks with real workers; unit tests use fakeredis)
docker run -d --name redis-grimoirelab -p 127.0.0.1:6379:6379 redis:7
docker exec redis-grimoirelab redis-cli ping    # PONG
```

Ports are bound to `127.0.0.1`, so the services are not reachable from other
machines.

On its first start MariaDB needs some seconds to initialize. A
`Can't connect to local server through socket` error right after `docker run`
only means it is not ready yet.

When you are done:

```bash
docker rm -f mariadb-grimoirelab redis-grimoirelab
```

SortingHat doesn't need these containers: its tests start their own MariaDB
with [testcontainers](https://testcontainers.com/). Docker only has to be
running.
