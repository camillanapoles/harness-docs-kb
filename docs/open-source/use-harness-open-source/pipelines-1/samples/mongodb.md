---
title: "mongodb"
path: /open-source/use-harness-open-source/pipelines-1/samples/mongodb.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Basic ExampleDirect link to heading(basic-example)

In the below example we demonstrate a pipeline that launches Mongo as a background step. The database server will be available at `mongo:27017`, where the hostname matches the background step name.

```
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: mongo
    type: background
    spec:
     container: mongo:4

## Common ProblemsDirect link to heading(common-problems)

### InitializationDirect link to heading(initialization)

If you are unable to connect to the Mongo container please make sure you are giving the instance adequate time to initialize and begin accepting connections.

### Incorrect HostnameDirect link to heading(incorrect-hostname)

You cannot use `127.0.0.1` or `localhost` to connect with the Mongo container. If you are unable to connect to Mongo please verify you are using the correct hostname, corresponding with the name of the container.

Bad:

Good:

| [Previous Memcached](../../../../open-source/use-harness-open-source/pipelines-1/samples/memcached.md) | [Next Mysql](../../../../open-source/use-harness-open-source/pipelines-1/samples/mysql.md) |

Last updated 2 months ago

Was this helpful?
```
   - name: ping
type: run
spec:
container: mongo:4
script: |-
sleep 5
mongo --host mongo --eval "db.version()"
```
```bash
   - name: ping
type: run
spec:
container: mongo:4
script: |-
sleep 5
mongo --host localhost --eval "db.version()"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for projects that have a MongoDB dependency.