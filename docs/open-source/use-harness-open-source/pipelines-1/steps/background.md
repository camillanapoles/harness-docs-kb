---
title: "background"
path: /open-source/use-harness-open-source/pipelines-1/steps/background.md
depth: 4
in_degree: 2
out_degree: 3
images_b64: 0
---
## CommunicationDirect link to heading(communication)

Background containers are reachable at a hostname identical to the container name.

This pipeline has a `ping` step that communicates with a Redis background step named `cache`.

```bash
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: cache
    type: background
    spec:
     container: redis
   - name: ping
    type: run
    spec:
     container: redis
     script: |-
      redis-cli -h cache ping
```
It is important to remember that after a container is started, the software running inside the container \(e.g. redis\) takes time to initialize and begin accepting connections.

There are two approaches to this problem:
1. Add a \(preferred\)
2. Add a

### Health checkDirect link to heading(health-check)

Use a commandline tool to check if a service is up and running.

This pipeline runs MySQL as a background step, with a run step that uses the `mysqladmin` tool to check if the MySQL server is available. Once the database is ready, the database creation command runs.

### SleepDirect link to heading(sleep)

Give the background step adequate time to initialize before attempting to connect.

A simple solution is to use the `sleep` command.

| [Previous Steps](../../../../open-source/use-harness-open-source/pipelines-1/steps.md) | [Next Plugin](../../../../open-source/use-harness-open-source/pipelines-1/steps/plugin.md) |

Last updated 7 days ago

Was this helpful?
```bash
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: database
    type: background
    spec:
     image: mysql:8.0
     envs:
      MYSQL_ALLOW_EMPTY_PASSWORD: "yes"
      MYSQL_DATABASE: gitness_db
      MYSQL_PASSWORD: gitness
      MYSQL_USER: gitness

   - name: healthcheck
    type: script
    spec:
     image: mysql:8.0
     run: |-
      while ! mysqladmin ping -h database -u gitness -pgitness --silent; do sleep 1; done
      mysql -h database -u gitness -pgitness -e "CREATE TABLE IF NOT EXISTS gitness_db.pipelines (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(50) NOT NULL);"
```
   - name: ping
type: run
spec:
container: redis
script: |-
sleep 5
redis-cli -h cache ping
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

[Background steps](../../../../open-source/use-harness-open-source/pipelines-1/reference/step-background.md) run dependent services for the duration of a stage.

Background steps run dependent services for the duration of a stage.

Background step exit codes are ignored. A non-zero exit code does not fail the overall pipeline.

Background containers tend to exit with a non-zero exit code, since they often need to be killed after the pipeline completes.