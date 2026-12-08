---
title: "postgres"
path: /open-source/use-harness-open-source/pipelines-1/samples/postgres.md
depth: 4
in_degree: 2
out_degree: 1
images_b64: 0
---
## Basic ExampleDirect link to heading(basic-example)

In the below example we demonstrate a pipeline that launches PostgreSQL as a background step. The database server will be available at `database:5432`, where the hostname matches the background step name.

```
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: database
    type: background
    spec:
     container: postgres:14.4-alpine
     envs:
      POSTGRES_DB: test
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: password

## Database SettingsDirect link to heading(database-settings)

The official Postgres image provides environment variables used at startup to create the default username, password, database and more. Please see the official image [documentation](https://hub.docker.com/_/postgres/) for more details.

## Common ProblemsDirect link to heading(common-problems)

### InitializationDirect link to heading(initialization)

If you are unable to connect to the Postgres container please make sure you are giving Postgres adequate time to initialize and begin accepting connections. The `pg_isready` tool provided by PostgreSQL can help ensure the database is ready to accept connections.

### Incorrect HostnameDirect link to heading(incorrect-hostname)

You cannot use `127.0.0.1` or `localhost` to connect with the PostgreSQL container. If you are unable to connect to the Postgres container please verify you are using the correct hostname, corresponding with the name of the postgres service container.

Bad:

Good:

| [Previous Php](../../../../open-source/use-harness-open-source/pipelines-1/samples/php.md) | [Next Python](../../../../open-source/use-harness-open-source/pipelines-1/samples/python.md) |

Last updated 2 months ago

Was this helpful?
```
   - name: database
type: background
spec:
container: postgres:14.4-alpine
envs:
POSTGRES_DB: test
POSTGRES_USER: postgres
POSTGRES_PASSWORD: password
```
```bash
   - name: test
type: run
spec:
envs:
PGPASSWORD: password
container: postgres:14.4-alpine
script: |-
until pg_isready -U postgres -h database; do sleep 2; done
psql -U postgres -d test -h database
```
```bash
   - name: test
type: run
spec:
envs:
PGPASSWORD: password
container: postgres:14.4-alpine
script: |-
psql -U postgres -d test -h localhost
```
```bash
   - name: test
type: run
spec:
envs:
PGPASSWORD: password
container: postgres:14.4-alpine
script: |-
psql -U postgres -d test -h database
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for projects that have a PostgreSQL dependency.