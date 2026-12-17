---
title: "Running n8n in Production on a Small Linux Server: PostgreSQL, HTTPS, Queue Mode and Backups"
seo_title: "n8n in Production: PostgreSQL, Queue Mode and Backups (2027)"
description: "A tested n8n production setup with Docker Compose: PostgreSQL, Caddy HTTPS, queue mode with task runners, a backup restored from an empty machine, and a rollback."
author: dragoi
guest: true
date: 2027-01-11 09:00:00 +0530
categories: [Self-Hosting, automation]
tags: [n8n, self-hosted, docker-compose, postgresql, redis, queue mode, caddy, backups, workflow automation, linux server]
hub: self-hosted-automation
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-11-n8n-production-postgresql-queue-mode-backups-images@main/2027-01-11-n8n-production-postgresql-queue-mode-backups.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-11-n8n-production-postgresql-queue-mode-backups-images@main/thumb-800w.webp
  alt: "A red plastic model-kit frame holding the words n8n in production and moulded parts for PostgreSQL, Redis, Caddy, a worker and a task runner"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
If you started n8n with its quick start, or you still run an older single-container setup with the default SQLite database, that was a fine way to start. This guide picks up where that stops being enough: when real workflows depend on it, when webhooks from other services need a stable HTTPS address, and when losing the server would mean losing your work.

> *Guest post by Dragoi B., who writes technical guides for NexonHost. Dragoi ran the steps here on a test machine, and the terminal output is from those runs. ScriptXeno checked the article against n8n's documentation and edited it for length and house style; our changes are listed at the end.*

If you followed ScriptXeno's [n8n installation guide](/posts/how-to-self-host-n8n-installation-guide/), you already run PostgreSQL and a separate task runner container, so you can skip the PostgreSQL section and continue from [the reverse proxy](#reverse-proxy-https-and-n8n_webhook_url). It's still worth checking that your setup uses `N8N_WEBHOOK_URL` and external task runners.

Everything here runs on any Linux VPS with Docker and Docker Compose. I'll assume a domain (`n8n.example.com`) pointing at the server and ports 80 and 443 open. Where something differs from what you may have read in older guides, I say so. A short list of [what I did not test](#what-i-did-not-test) is near the end.

> **Tested with:** n8n 3.6.4, PostgreSQL 17.12, Redis 8.12.2, Caddy 2.11.9, Docker Engine 29.10.2 and Compose v5.8.1, on Debian 13 with 8 vCPU and 16 GB RAM, on 15 and 16 December 2026. The `n8nio/runners` image was the same version as n8n. The upgrade test started from n8n 3.5.8.

## Key takeaways

- On n8n 3.x, an encrypted credentials export from your old SQLite instance won't decrypt on the new one, even with the same `N8N_ENCRYPTION_KEY`. Export them decrypted, import, then delete the files.
- Queue mode costs memory before it does any heavy work: about 870 MiB for n8n, one worker, PostgreSQL and Redis on the test machine. Many small servers don't need it.
- In queue mode, each worker needs its own task runner container. Scaling both with `--scale` left one worker with no runner, and all six Code node calls failed.
- Keep binary data in the default `database` mode when you use queue mode. `filesystem` only works if the worker shares the main instance's volume.
- A `pg_dump` plus the encryption key was enough to rebuild the queue-mode stack from nothing. To roll back an upgrade, restore into a freshly created database, not over the upgraded one.

## Signs you've outgrown the single container

- **Execution data keeps growing.** SQLite stores every execution in one file. Without pruning it grows, and backups and maintenance get slower.
- **You need concurrent load.** SQLite serializes writes. Many parallel webhook executions can mean lock contention.
- **Webhooks advertise the wrong URL.** Behind a proxy, n8n builds webhook URLs from its own host and port. In my test, with `N8N_HOST` set but no `N8N_WEBHOOK_URL`, the editor showed `http://n8n.example.test:5678/` as the base address, port included. External services can't reach that.
- **There's no backup and restore plan.** The `~/.n8n` folder holds the database and the encryption key. Losing the key makes stored credentials unreadable.

The fixes, in order: PostgreSQL, a proper reverse proxy, queue mode if you actually need it, and backups you have restored at least once.

![Request path in queue mode: Caddy passes HTTPS requests to the n8n main process, which puts jobs on Redis. A worker with its own task runner takes them, and both n8n processes use PostgreSQL](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-11-n8n-production-postgresql-queue-mode-backups-images@main/queue-mode-layout.webp){: width="1200" height="630" }
_The full stack this guide ends with. Stop after PostgreSQL and Caddy if your workflows are light._

## Moving to PostgreSQL

### The Compose file

Create a project folder, for example `/opt/n8n`, with a `.env` file:

```bash
N8N_VERSION=3.6.4
POSTGRES_VERSION=17.12-alpine
REDIS_VERSION=8.12.2-alpine
CADDY_VERSION=2.11.9
POSTGRES_USER=n8n
POSTGRES_PASSWORD=change-me-to-a-long-random-string
POSTGRES_DB=n8n
N8N_ENCRYPTION_KEY=paste-your-existing-key-here
N8N_RUNNERS_AUTH_TOKEN=change-me-to-a-long-random-string
N8N_HOST=n8n.example.com
GENERIC_TIMEZONE=Europe/Berlin
```
{: file=".env" }

**Pin versions.** `latest` turns every `docker compose pull` into an unplanned upgrade. These tags match the exact versions I tested. Pin the full version, and treat the PostgreSQL major version as fixed, because you can't change majors by swapping the image.

**The encryption key matters most.** n8n encrypts stored credentials with `N8N_ENCRYPTION_KEY`. If you don't set it, n8n generates one on first start and saves it in `/home/node/.n8n/config` inside the container. Copy the existing key from that file into `.env`:

```bash
docker exec -it n8n cat /home/node/.n8n/config
```

Then `docker-compose.yml`:

```yaml
services:
  postgres:
    image: postgres:${POSTGRES_VERSION}
    restart: unless-stopped
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: ${POSTGRES_DB}
    volumes:
      - pg_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER} -d ${POSTGRES_DB}"]
      interval: 10s
      timeout: 5s
      retries: 5

  n8n:
    image: docker.n8n.io/n8nio/n8n:${N8N_VERSION}
    restart: unless-stopped
    environment:
      DB_TYPE: postgresdb
      DB_POSTGRESDB_HOST: postgres
      DB_POSTGRESDB_PORT: 5432
      DB_POSTGRESDB_DATABASE: ${POSTGRES_DB}
      DB_POSTGRESDB_USER: ${POSTGRES_USER}
      DB_POSTGRESDB_PASSWORD: ${POSTGRES_PASSWORD}
      N8N_ENCRYPTION_KEY: ${N8N_ENCRYPTION_KEY}
      N8N_HOST: ${N8N_HOST}
      N8N_PROTOCOL: https
      N8N_PORT: 5678
      N8N_WEBHOOK_URL: https://${N8N_HOST}/
      N8N_PROXY_HOPS: 1
      GENERIC_TIMEZONE: ${GENERIC_TIMEZONE}
      EXECUTIONS_DATA_PRUNE: "true"
      EXECUTIONS_DATA_MAX_AGE: 336
      N8N_RUNNERS_MODE: external
      N8N_RUNNERS_AUTH_TOKEN: ${N8N_RUNNERS_AUTH_TOKEN}
      N8N_RUNNERS_BROKER_LISTEN_ADDRESS: 0.0.0.0
    volumes:
      - n8n_data:/home/node/.n8n
      - ./backups:/backups
    depends_on:
      postgres:
        condition: service_healthy

  n8n-runners:
    image: n8nio/runners:${N8N_VERSION}
    restart: unless-stopped
    environment:
      N8N_RUNNERS_AUTH_TOKEN: ${N8N_RUNNERS_AUTH_TOKEN}
      N8N_RUNNERS_TASK_BROKER_URI: http://n8n:5679
    depends_on:
      - n8n

volumes:
  pg_data:
  n8n_data:
```
{: file="docker-compose.yml" }

A few notes on that file:

- The n8n container publishes no port. Only the reverse proxy is reachable from outside.
- `EXECUTIONS_DATA_MAX_AGE` is in hours, so 336 keeps two weeks of execution history.
- Create the backups folder first and make it writable for the container user: `mkdir backups && sudo chown 1000:1000 backups`.
- The `n8n-runners` service runs n8n's task runners in a separate container. [Task runners in external mode](#task-runners-in-external-mode) explains why. `N8N_RUNNERS_AUTH_TOKEN` is a secret shared between n8n and the runners, so use a long random value.
- The runners image must have the same version as n8n, which the shared `N8N_VERSION` takes care of. `docker.n8n.io/n8nio/runners:3.6.4` did not exist when I pulled it, while `n8nio/runners:3.6.4` on Docker Hub did, so the Compose files use the Docker Hub name.

n8n started cleanly on PostgreSQL 17 and ran its database migrations on first start.

### Migrating an existing SQLite instance

n8n's CLI exports workflows and credentials to JSON. There is one catch that older guides miss: on n8n 3.x the usual encrypted credentials export does not survive the move.

I first followed the classic recipe: export credentials (encrypted), start the new stack with the same `N8N_ENCRYPTION_KEY`, import. The import said "Successfully imported 1 credential", but the first workflow that used it failed with a 500 and this in the log:

```text
Credentials could not be decrypted. The likely reason is that a different "encryptionKey" was used to encrypt the data.
Encryption key not found: YoJvvbruzWm1B7gh
```

n8n 3.x encrypts each credential with a data key that is stored in the database (a `deployment_key` table, itself protected by `N8N_ENCRYPTION_KEY`), and the ciphertext carries that key's ID. A credentials file exported from the old database refers to a key the new database doesn't have, so the same master key isn't enough. On n8n 2.50.12 the ciphertext has the older format with no key ID, but I did not test a full migration on 2.x or 1.x.

The fix I tested on 3.6.4 is to export the credentials decrypted, so the new instance encrypts them with its own keys on import. On the old container:

```bash
docker exec -u node n8n mkdir -p /home/node/.n8n/migrate
docker exec -u node n8n n8n export:workflow --backup --output=/home/node/.n8n/migrate/workflows/
docker exec -u node n8n n8n export:credentials --backup --decrypted --output=/home/node/.n8n/migrate/credentials/
docker cp n8n:/home/node/.n8n/migrate ./migrate
```

`--backup` writes one file per item.

> The credentials files are now plain text. Keep them off shared folders, and delete them as soon as the import has been checked, including the copy inside the old container's data folder.
{: .prompt-warning }

Stop the old container, start the new stack, and import:

```bash
docker compose up -d postgres n8n
cp -r ./migrate ./backups/
docker compose exec -u node n8n n8n import:credentials --separate --input=/backups/migrate/credentials/
docker compose exec -u node n8n n8n import:workflow --separate --input=/backups/migrate/workflows/
docker compose restart n8n
rm -rf ./migrate ./backups/migrate
```

The two imports printed this:

```text
Successfully imported 1 credential.

Importing 1 workflows...
Deactivating workflow "Echo via header auth".
Successfully imported 1 workflow.
```

Here is what carried over, and what didn't:

| Item | Carried over? | What to do |
|---|---|---|
| Workflows and credentials | Yes | Call a workflow that uses a stored credential |
| Active state | No, the import deactivates workflows | Re-activate the ones that should run |
| Users | No | Create the owner account again |
| Execution history | No | Nothing, the list starts empty |

Check it properly: open the editor, set up the owner account, activate the workflow and call its webhook. In my test the workflow sends a stored Header Auth credential to a small echo service, so a correct response proves the credential decrypted:

```json
{"echo":true,"x_api_key":"super-secret-test-value-123"}
```

n8n also has `export:entities` and `import:entities` commands for copying a whole instance. They are marked "under development", and in my test the import stopped with the same "Encryption key not found" error, so I would not rely on them yet.

## Reverse proxy, HTTPS and N8N_WEBHOOK_URL

Caddy gets and renews Let's Encrypt certificates on its own, which keeps the setup short. Add it to the Compose file, and add `caddy_data:` under `volumes:`.

```yaml
  caddy:
    image: caddy:${CADDY_VERSION}
    restart: unless-stopped
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./Caddyfile:/etc/caddy/Caddyfile:ro
      - caddy_data:/data
    depends_on:
      - n8n
```
{: file="docker-compose.yml" }

```text
n8n.example.com {
    reverse_proxy n8n:5678
}
```
{: file="Caddyfile" }

Caddy passes WebSocket connections through by default, which the n8n editor needs. With Nginx you'd have to add the `Upgrade` and `Connection` headers yourself.

> My test machine has no public DNS name, so I could not get a real Let's Encrypt certificate. I ran the same Caddyfile with one extra line, `tls internal`, which makes Caddy issue a certificate from its own local certificate authority. The proxying, HTTPS, redirect and webhook behaviour below is real. In production, leave `tls internal` out.
{: .prompt-info }

Three settings make URLs correct behind the proxy:

- **`N8N_WEBHOOK_URL`** is the public base URL n8n uses when it shows and registers webhook URLs.
- **`N8N_PROTOCOL` and `N8N_HOST`** are used to build editor and OAuth callback URLs.
- **`N8N_PROXY_HOPS=1`** tells n8n to trust one proxy's `X-Forwarded-*` headers.

Older guides call the first one `WEBHOOK_URL`. That name still works on 3.6.4, but n8n's docs say `N8N_WEBHOOK_URL` [replaces it from n8n 2.35.0](https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/configuration-examples/configure-webhook-urls-with-reverse-proxy), and n8n warns about it at startup. This is what my instance reported with each setting:

| Variable set | Base URL n8n reports | Startup warning |
|---|---|---|
| `N8N_WEBHOOK_URL` | `https://n8n.example.test/` | None |
| `WEBHOOK_URL` | `https://n8n.example.test/` | Use `N8N_WEBHOOK_URL` instead |
| Neither | `http://n8n.example.test:5678/` | Not recorded |

To check yours, create a workflow with a Webhook node and activate it. Its production URL should start with `https://n8n.example.com/webhook/`. Then call it from another machine:

```bash
curl -i https://n8n.example.com/webhook/hello
```

My call through Caddy returned `HTTP/2 200` over TLS 1.3. A plain `http://` request to the same host answered 308 and redirected to HTTPS, which Caddy does automatically.

## Queue mode with Redis and workers

By default one n8n process does everything: the editor, triggers, webhooks and executions. In queue mode the main process only receives triggers and webhooks and puts executions on a Redis queue. Separate worker processes take jobs from it and run them.

### When it's worth it

On a small server, often it isn't. Workers on the same 2 to 4 GB machine compete for the same CPU and RAM, and you add Redis to run and monitor. This is what `docker stats` showed on my test machine after a handful of executions:

| Container | Memory |
|---|---|
| n8n main | about 413 MiB |
| One worker | 382 MiB |
| PostgreSQL | 65 MiB |
| Redis | 6 MiB |
| **Total** | **roughly 870 MiB** |

That is before your workflows do anything heavy, and a second n8n process costs about 400 MiB on its own. Queue mode pays off when:

- long or heavy executions slow down the editor and webhook responses,
- you get bursts of webhooks and want to cap how many run at once,
- you plan to add workers on a second server later.

If your workflows are light and infrequent, PostgreSQL plus pruning is enough.

### Setting it up

Add Redis and a worker, and switch the main instance to queue mode. Every n8n process must share the same database and the same `N8N_ENCRYPTION_KEY`. A YAML anchor keeps those shared variables in one place:

```yaml
x-n8n-env: &n8n-env
  DB_TYPE: postgresdb
  DB_POSTGRESDB_HOST: postgres
  DB_POSTGRESDB_PORT: 5432
  DB_POSTGRESDB_DATABASE: ${POSTGRES_DB}
  DB_POSTGRESDB_USER: ${POSTGRES_USER}
  DB_POSTGRESDB_PASSWORD: ${POSTGRES_PASSWORD}
  N8N_ENCRYPTION_KEY: ${N8N_ENCRYPTION_KEY}
  GENERIC_TIMEZONE: ${GENERIC_TIMEZONE}
  EXECUTIONS_MODE: queue
  QUEUE_BULL_REDIS_HOST: redis
  QUEUE_BULL_REDIS_PORT: 6379
  N8N_RUNNERS_MODE: external
  N8N_RUNNERS_AUTH_TOKEN: ${N8N_RUNNERS_AUTH_TOKEN}
  N8N_RUNNERS_BROKER_LISTEN_ADDRESS: 0.0.0.0

services:
  # ...postgres and caddy as before...

  redis:
    image: redis:${REDIS_VERSION}
    restart: unless-stopped
    volumes:
      - redis_data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

  n8n:
    # image, restart and volumes stay as before
    environment:
      <<: *n8n-env
      N8N_HOST: ${N8N_HOST}
      N8N_PROTOCOL: https
      N8N_PORT: 5678
      N8N_WEBHOOK_URL: https://${N8N_HOST}/
      N8N_PROXY_HOPS: 1
      EXECUTIONS_DATA_PRUNE: "true"
      EXECUTIONS_DATA_MAX_AGE: 336
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy

  n8n-worker:
    image: docker.n8n.io/n8nio/n8n:${N8N_VERSION}
    restart: unless-stopped
    command: worker --concurrency=5
    environment:
      <<: *n8n-env
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy

  # takes the place of the n8n-runners service
  n8n-worker-runners:
    image: n8nio/runners:${N8N_VERSION}
    restart: unless-stopped
    environment:
      N8N_RUNNERS_AUTH_TOKEN: ${N8N_RUNNERS_AUTH_TOKEN}
      N8N_RUNNERS_TASK_BROKER_URI: http://n8n-worker:5679
    depends_on:
      - n8n-worker

volumes:
  # add redis_data: next to pg_data, n8n_data and caddy_data
```
{: file="docker-compose.yml" }

Two details from my run:

- Older guides also set `OFFLOAD_MANUAL_EXECUTIONS_TO_WORKERS=true`. On n8n 3.6.4 that variable is deprecated: the startup log says manual executions are always routed to workers in queue mode, and tells you to remove it. Leave it out.
- The worker needs no volume and no published port. It logged `n8n worker is now ready` with `Concurrency: 5` and `Queue: jobs`. `--concurrency` caps parallel jobs per worker, so start low on a small server.

To see that the worker does the work, I called a webhook five times through the proxy. The main container logged each job being handed over, and the worker logged running it:

```text
n8n-1        | Enqueued execution 4 (job 3)
n8n-1        | Execution 4 (job 3) finished
n8n-worker-1 | Worker started execution 4 (job 3)
n8n-worker-1 | Worker finished execution 4 (job 3)
```

All five executions showed up as `success` in the database, and Redis held the job counter at 5. Watch it yourself with `docker compose logs -f n8n-worker`.

Adding a second worker takes more than `--scale` once you use external task runners. I tried it, and the next section shows what went wrong. I did not test how two workers behave under real load.

### Task runners in external mode

The Code node runs its JavaScript or Python in a task runner. By default n8n starts the runner itself, as a child process: this is internal mode. The [n8n task runner docs](https://docs.n8n.io/deploy/host-n8n/configure-n8n/set-up-task-runners) say internal mode is deprecated from n8n 3.0 and will be removed in a future version. They don't recommend it for production, because code that escapes the runner has the same access as n8n, including stored credentials. In external mode, a separate container from the `n8nio/runners` image runs the runners and connects to n8n.

For queue mode, the same page says: "When using Queue mode, each worker needs to have its own sidecar container for task runners." Because executions run on the workers, the runner sidecar belongs to the worker. The Compose file above does that with `n8n-worker-runners`. The main instance gets `N8N_RUNNERS_MODE: external` through the shared anchor, but no sidecar of its own.

I tested four layouts with a workflow whose webhook calls a Code node:

| Layout | Code node result |
|---|---|
| Regular mode, main instance plus `n8n-runners` | Worked, HTTP 200, and the startup deprecation notice was gone |
| Queue mode, one worker with its sidecar | Worked, HTTP 200, executed on the worker |
| Queue mode, sidecar stopped | Failed, HTTP 500 after `Task request timed out`; no fallback to an internal runner |
| Queue mode, two workers and two sidecars via `--scale` | All six calls failed with HTTP 500 |

With one worker and its sidecar, the runners register with the worker, not with the main instance:

```text
n8n-worker-1 | n8n Task Broker ready on 0.0.0.0, port 5679
n8n-worker-1 | Registered runner "launcher-python" (2af70611553f6b5a)
n8n-worker-1 | Registered runner "launcher-javascript" (18e46e2696e24f2f)

$ curl https://n8n.example.test/webhook/code2
{"code_node_ran":true,"at":"2026-12-16T09:04:59.637Z"}  [http 200]
```

The scaling command was `docker compose up -d --scale n8n-worker=2 --scale n8n-worker-runners=2`. It did not pair each sidecar with its own worker. Both runner containers resolved the service name `n8n-worker`, and both connected to the same worker, so the other one had no runner. Going back to one worker and one sidecar worked again.

**If you run more than one worker with Compose, don't rely on `--scale` for the runner sidecars.** Give each worker its own named runner service that points at that worker. I did not test that layout.

### Where binary data lives in queue mode

Binary data is any file a workflow creates or handles, such as a download or a generated report. The [n8n docs on handling binary data](https://docs.n8n.io/deploy/host-n8n/configure-n8n/scaling/handle-binary-data) say the default storage mode is `filesystem` in regular mode, but `database` in queue mode. They also say that if you use `filesystem` in queue mode, every main instance, worker and webhook processor that handles binary data must see the same shared volume at the same path.

I tested this on the queue-mode stack above. The workflow is small: a Webhook node, a Code node that produces a line of text, and a Convert to File node that turns it into a text file, which the webhook returns.

| Storage mode | Worker volume | Webhook result |
|---|---|---|
| `database` (default, variable unset) | None | File returned, HTTP 200 |
| `filesystem` | None | HTTP 500, `File not found` |
| `filesystem` | Shares `n8n_data` with the main instance | File returned, HTTP 200 |

**In `database` mode**, the file was in PostgreSQL, in the `binary_data` table, and not on disk. The storage folder under `/home/node/.n8n` was empty on both containers. The worker wrote the file into the database, and the main instance could read it back, both for the webhook response and when I asked for the file the way the editor does.

**In `filesystem` mode with no shared volume**, I set `N8N_DEFAULT_BINARY_DATA_MODE=filesystem` on both processes and restarted them. The worker finished the job, but the main instance could not read the result:

```text
n8n-worker-1 | Worker started execution 2 (job 2)
n8n-worker-1 | Worker finished execution 2 (job 2)
n8n-1        | Error in handling webhook request GET /webhook/binfs: There was a problem executing the workflow
n8n-1        | ResponseError: File not found
```

The worker had written the file to its own container filesystem. This failure is easy to miss, because the execution list shows `success`: the worker did finish, and only the response failed.

**With a shared volume**, the same mode worked. I mounted the main instance's volume on the worker at the same path:

```yaml
  n8n-worker:
    # ...as before...
    volumes:
      - n8n_data:/home/node/.n8n
```

In short, the default `database` mode needs no extra setup in queue mode. The [binary data environment variable docs](https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/use-environment-variables/binary-data) also mention S3 and Azure Blob Storage as external storage on licensed self-hosted plans. I did not test those.

## Backups, a tested restore and safe upgrades

A backup needs two things: the PostgreSQL database and the encryption key. Without the key, the credentials in the dump can't be decrypted.

> **Without queue mode, there is a third.** Regular mode stores binary files on disk in the `n8n_data` volume by default, so `pg_dump` doesn't include them. If you need the files from past executions, back up that volume too.
{: .prompt-warning }

### Backing up

```bash
#!/usr/bin/env bash
set -euo pipefail
cd /opt/n8n
TS=$(date +%F-%H%M)
docker compose exec -T postgres pg_dump -U n8n -d n8n -Fc > "backups/n8n-$TS.dump"
find backups -name 'n8n-*.dump' -mtime +14 -delete
```
{: file="backup.sh" }

Run it from cron (`0 3 * * * /opt/n8n/backup.sh`) and copy `backups/` off the server, for example with restic or rclone to object storage. Store `.env`, which holds the key, separately in a password manager. On my test instance, with two workflows, two credentials and seven executions, the dump was 834 KB and took under half a second.

### Restoring (do it once before you need it)

I took a backup, then deleted the whole stack including every volume (`docker compose down -v`: database, n8n's data folder, Redis and Caddy data), so nothing was left except the dump and the `.env` file. Then, on the empty machine:

```bash
docker compose up -d --wait postgres
docker compose exec -T postgres pg_restore -U n8n -d n8n --clean --if-exists < backups/n8n-YYYY-MM-DD-HHMM.dump
docker compose up -d
```

`--wait` makes Compose wait until PostgreSQL reports healthy before the command returns, so `pg_restore` can't start before the database accepts connections. If you leave out the health check, or use an older Compose without `--wait`, wait until `docker compose exec postgres pg_isready -U n8n` succeeds.

I ran the restore on both test days, the second time with `--wait` and external task runners. `pg_restore` exited with 0 each time, in about 1.5 seconds on the first run, and the row counts matched what I had before the wipe:

| Restore | Workflows | Credentials | Executions |
|---|---|---|---|
| 15 December | 2 | 2 | 7 |
| 16 December, with `--wait` | 3 | 1 | 7 |

After starting everything on the first run:

- I logged in with the original owner account, and both workflows were still active.
- Both webhooks answered through the proxy, and the responses carried the two stored secrets. The credentials decrypted even though n8n's own data folder, including its `config` file, had been deleted, because `N8N_ENCRYPTION_KEY` was set in `.env`.
- The new webhook calls were executed by the worker, not the main process.

On the second run, the webhook with the stored credential returned its value, and the Code node workflow ran through the external runner. The restores happened on the same machine, not a second server. The steps don't depend on that, but I can't claim I tested it.

### What a wrong key looks like

I also tested a wrong key, because that's how a lost `.env` shows up. n8n refuses to start. With an old `config` file present it says "Mismatching encryption keys". On a fresh data volume it fails with "Deployment key 'signing.hmac' cannot be read with this instance encryption key".

One gotcha: that failed start still wrote the wrong key into a new `config` file, so when I put the correct key back, n8n kept refusing until I deleted the data volume. If you hit this, remove the n8n data volume (not the database) and start again with the right key. If that volume already holds binary files you want, copy them out first.

### Upgrading safely

I tested this routine going from n8n 3.5.8 to 3.6.4 on a separate stack with a credential and an active webhook workflow.

1. Read the release notes for every version between yours and the target, looking for breaking changes.
2. Run the backup script.
3. Change `N8N_VERSION` in `.env`, then run `docker compose pull && docker compose up -d`. n8n runs database migrations on start, so watch `docker compose logs -f n8n`. This hop ran 32 migrations and was ready in under a minute.
4. Check it: log in, run a workflow that uses credentials, call a webhook. Mine returned the stored credential value as before.
5. If it fails, roll back: set the old version, restore the dump from step 2 into a fresh database, start again.

These are the rollback commands. Use the stop line that matches your setup, because Compose stops with an error if you name a service that isn't in your file.

```bash
# queue mode:
docker compose stop n8n n8n-worker n8n-worker-runners
# without queue mode, run this instead:
# docker compose stop n8n n8n-runners

docker compose exec -T postgres psql -U n8n -d postgres \
  -c "DROP DATABASE n8n WITH (FORCE)" \
  -c "CREATE DATABASE n8n OWNER n8n"
docker compose exec -T postgres pg_restore -U n8n -d n8n --exit-on-error < backups/n8n-before-upgrade.dump
# set N8N_VERSION in .env back to the old version
docker compose up -d --wait
```

**Why drop the database first?** Because restoring over the upgraded one leaves the newer version's tables behind. I tried both on the queue-mode stack:

| Rollback method | `pg_restore` result | Tables afterwards |
|---|---|---|
| `--clean --if-exists` over the upgraded database | Exit 1, 32 errors ignored | 208, including 8 that 3.5.8 never had |
| Fresh database | Exit 0 | 200, identical to the 3.5.8 list |

`--clean` only drops objects that are in the dump, so the tables 3.6.4 had added stayed. After the fresh-database restore, n8n reported version 3.5.8 and the webhook returned the stored credential value with HTTP 200. Deleting every volume with `docker compose down -v` and restoring from there also worked.

**Why not just put the old image back?** Out of curiosity I tried: 3.5.8 started on the database that 3.6.4 had already migrated, and the webhook still worked. That was one small hop, and it may not hold for a bigger one, since migrations aren't designed to run backwards. Restoring the dump is the way back that doesn't depend on luck.

## What I did not test

- **Let's Encrypt itself.** I used Caddy's local CA. The production Caddyfile is the same without `tls internal`.
- **Nginx.** Only Caddy was run.
- **Real load, or a working setup with more than one worker.** The queue tests were a few calls at a time on one worker. The two-worker test failed because `--scale` did not pair the runner sidecars, and I did not test one named runner service per worker.
- **Task runners under load, or Python Code nodes.** I ran JavaScript Code nodes only, a few calls at a time.
- **External binary storage (S3, Azure Blob Storage).** Only the `database` and `filesystem` modes were tested in queue mode, with one worker.
- **Older n8n lines.** The migration findings are from n8n 3.6.4. On 1.x and 2.x the credentials format differs, so test your own migration with a throwaway credential before you rely on it.

## Production checklist

- [ ] PostgreSQL and n8n versions pinned
- [ ] `N8N_ENCRYPTION_KEY` set explicitly and stored outside the server
- [ ] HTTPS via reverse proxy; n8n port not published
- [ ] `N8N_WEBHOOK_URL` set and checked with an external call
- [ ] Task runners in external mode (`n8nio/runners`, same version as n8n), one sidecar per queue-mode worker
- [ ] Execution pruning on
- [ ] Queue mode only if your load needs it
- [ ] Nightly `pg_dump`, copied off-site, plus the `n8n_data` volume if you run regular mode
- [ ] A restore tested from an empty machine
- [ ] Upgrade routine: notes, backup, upgrade, verify, rollback by restore into a fresh database

Once the server is solid, the next question is what to run on it. Sohel Ahmed's [three n8n workflows for small businesses](/posts/n8n-workflows-small-business/) come with JSON exports you can import.

## What ScriptXeno changed

Dragoi's commands, results and conclusions are unchanged. We turned repeated terminal output into tables, and added the key takeaways, the diagram and the link to Sohel's workflows. We also added three clarifications: regular mode keeps binary files outside the database dump, the plain-text credentials export leaves a copy in the old container's data folder, and the queue-mode runner service takes the place of the regular-mode one.

## Sources

- n8n docs: [webhook URLs behind a reverse proxy](https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/configuration-examples/configure-webhook-urls-with-reverse-proxy)
- n8n docs: [set up task runners](https://docs.n8n.io/deploy/host-n8n/configure-n8n/set-up-task-runners)
- n8n docs: [enable queue mode](https://docs.n8n.io/deploy/host-n8n/configure-n8n/scaling/enable-queue-mode)
- n8n docs: [handle binary data](https://docs.n8n.io/deploy/host-n8n/configure-n8n/scaling/handle-binary-data) and [binary data environment variables](https://docs.n8n.io/deploy/host-n8n/configure-n8n/basic-configuration/use-environment-variables/binary-data)
- PostgreSQL docs: [pg_restore](https://www.postgresql.org/docs/17/app-pgrestore.html)
- Caddy docs: [reverse_proxy](https://caddyserver.com/docs/caddyfile/directives/reverse_proxy)

---

**About the author:** Dragoi B. writes technical guides for [NexonHost](https://nexonhost.com/self-hosted-n8n-server){:rel="nofollow"}, a Romanian dedicated server and VPS provider.
