---
title: "mysql"
path: /open-source/use-harness-open-source/pipelines-1/samples/mysql.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Basic ExampleDirect link to heading(basic-example)

In the below example we demonstrate a pipeline that launches MySQL as a background step. The database server will be available at `database:3306`, where the hostname matches the background step name.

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
     container: mysql
     envs:
      MYSQL_ALLOW_EMPTY_PASSWORD: "yes"
      MYSQL_DATABASE: test

## Database OptionsDirect link to heading(database-options)

If you need to start the mysql container with additional runtime options you can override the entrypoint and command arguments.

## Database SettingsDirect link to heading(database-settings)

The official MySQL image provides environment variables used at startup to create the default username, password, database and more. Please see the official image [documentation](https://hub.docker.com/_/mysql/) for more details.

## Common ProblemsDirect link to heading(common-problems)

### InitializationDirect link to heading(initialization)

If you are unable to connect to the MySQL container please make sure you are giving MySQL adequate time to initialize and begin accepting connections.

### Incorrect HostnameDirect link to heading(incorrect-hostname)

You cannot use `127.0.0.1` or `localhost` to connect with the Mysql container. If you are unable to connect to Mysql please verify you are using the correct hostname, corresponding with the name of the mysql service container.

Bad:

Good:

| [Previous Mongodb](../../../../open-source/use-harness-open-source/pipelines-1/samples/mongodb.md) | [Next Nats](../../../../open-source/use-harness-open-source/pipelines-1/samples/nats.md) |

Last updated 2 months ago

Was this helpful?
```
   - name: database
type: background
spec:
container: mysql
entrypoint: "mysqld"
args: [ "--character-set-server=utf8mb4" ]
envs:
MYSQL_ALLOW_EMPTY_PASSWORD: "yes"
MYSQL_DATABASE: test
```
```bash
   - name: test
type: run
spec:
container: mysql
script: |-
sleep 15
mysql -u root -h database --execute="SELECT VERSION();"
```
```bash
   - name: test
type: run
spec:
container: mysql
script: |-
sleep 15
mysql -u root -h localhost --execute="SELECT VERSION();"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for projects that have a MySQL dependency.