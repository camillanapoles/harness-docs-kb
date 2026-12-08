---
title: "redis"
path: /open-source/use-harness-open-source/pipelines-1/samples/redis.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Basic ExampleDirect link to heading(basic-example)

In the below example we demonstrate a pipeline that launches Redis as a background step. The database server will be available at `redis:6379`, where the hostname matches the background step name.

```bash
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: redis
    type: background
    spec:
     container: redis
   - name: test
    type: run
    spec:
     container: redis
     script: |-
      sleep 5
      redis-cli -h redis ping
      redis-cli -h redis set FOO bar
      redis-cli -h redis get FOO
```
## Common ProblemsDirect link to heading(common-problems)

### InitializationDirect link to heading(initialization)

If you are unable to connect to the Redis container please make sure you are giving Redis adequate time to initialize and begin accepting connections.

### Incorrect HostnameDirect link to heading(incorrect-hostname)

You cannot use `127.0.0.1` or `localhost` to connect with the Redis container. If you are unable to connect to the Redis container please verify you are using the correct hostname, corresponding with the name of the redis service container.

Bad:

Good:

| [Previous R](../../../../open-source/use-harness-open-source/pipelines-1/samples/r.md) | [Next Rethinkdb](../../../../open-source/use-harness-open-source/pipelines-1/samples/rethinkdb.md) |

Last updated 2 months ago

Was this helpful?
```bash
   - name: test
    type: run
    spec:
     container: redis
     script: |-
      sleep 5
      redis-cli -h redis ping
```
```bash
   - name: test
    type: run
    spec:
     container: redis
     script: |-
      sleep 5
      redis-cli -h localhost ping
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for projects that have a Redis dependency.