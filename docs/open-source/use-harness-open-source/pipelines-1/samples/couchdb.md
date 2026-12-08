---
title: "couchdb"
path: /open-source/use-harness-open-source/pipelines-1/samples/couchdb.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## CouchDBDirect link to heading(couchdb)

This guide covers configuring continuous integration pipelines for projects that have a CouchDB dependency.

### Basic ExampleDirect link to heading(basic-example)

In the below example we demonstrate a pipeline that launches CouchDB as a background step. The database server will be available at `database:5984`, where the hostname matches the background step name.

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
     container: couchdb:3.3.2
     envs:
      COUCHDB_USER: admin
      COUCHDB_PASSWORD: password

   - name: test
    type: run
    spec:
     container: couchdb:3.3.2
     script: |-
      sleep 15
      curl http://database
```
## Common ProblemsDirect link to heading(common-problems)

### InitializationDirect link to heading(initialization)

If you are unable to connect to the CouchDB container please make sure you are giving the instance adequate time to initialize and begin accepting connections.

### Incorrect HostnameDirect link to heading(incorrect-hostname)

You cannot use `127.0.0.1` or `localhost` to connect with the database. If you are unable to connect to the database please verify you are using the correct hostname, corresponding with the name of the container.

Bad:

Good:

| [Previous Clojure](../../../../open-source/use-harness-open-source/pipelines-1/samples/clojure.md) | [Next Cpp](../../../../open-source/use-harness-open-source/pipelines-1/samples/cpp.md) |

Last updated 2 months ago

Was this helpful?
```
   - name: test
    type: script
    spec:
     image: couchdb:3.3.2
     run: |-
      sleep 15
      curl http://database
```
```
   - name: test
    type: script
    spec:
     image: couchdb:3.3.2
     run: |-
      sleep 15
      curl http://localhost
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.