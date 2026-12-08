---
title: "elasticsearch"
path: /open-source/use-harness-open-source/pipelines-1/samples/elasticsearch.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Basic ExampleDirect link to heading(basic-example)

In the below example we demonstrate a pipeline that launches Elasticsearch as a background step. The elastic server will be available at `database:9200`, where the hostname matches the background step name.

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
     container: elasticsearch:7.17.12
     envs:
      discovery.type: single-node

   - name: test
    type: run
    spec:
     container: alpine
     script: |-
      apk add curl
      sleep 45
      curl http://database
```
## Common ProblemsDirect link to heading(common-problems)

### InitializationDirect link to heading(initialization)

If you are unable to connect to the Elastic container please make sure you are giving the instance adequate time to initialize and begin accepting connections.

### Incorrect HostnameDirect link to heading(incorrect-hostname)

You cannot use `127.0.0.1` or `localhost` to connect with the database. If you are unable to connect to the database please verify you are using the correct hostname, corresponding with the name of the container.

Bad:

Good:

| [Previous Docker \(dind\)](../../../../open-source/use-harness-open-source/pipelines-1/samples/docker_dind.md) | [Next Elixir](../../../../open-source/use-harness-open-source/pipelines-1/samples/elixir.md) |

Last updated 2 months ago

Was this helpful?
```
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test
    type: script
    spec:
     image: alpine
     run: |-
      apk add curl
      sleep 45
      curl http://database
```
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
     image: elasticsearch:7.17.12
     envs:
      discovery.type: single-node

   - name: test
    type: script
    spec:
     image: alpine
     run: |-
      apk add curl
      sleep 45
      curl http://localhost
```
   - name: test
type: script
spec:
image: alpine
run: |-
apk add curl
sleep 45
curl http://database
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for projects that have a Elasticsearch dependency.