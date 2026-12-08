---
title: "docker_dind"
path: /open-source/use-harness-open-source/pipelines-1/samples/docker_dind.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Basic ExampleDirect link to heading(basic-example)

In the below example we demonstrate a pipeline that launches a Docker service container \(Docker-in-Docker\). The service container is run in privileged mode.

```bash
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   volumes:
   - name: dockersock
    spec: {}
    type: temp
   steps:
   - name: dind
    type: background
    spec:
     container:
      image: docker:dind
      privileged: true
     mount:
     - name: dockersock
      path: /var/run

   - name: test
    type: run
    spec:
     container: docker:dind
     mount:
     - name: dockersock
      path: /var/run
     script: |-
      sleep 5
      docker ps -a
```
| [Previous Dart](../../../../open-source/use-harness-open-source/pipelines-1/samples/dart.md) | [Next Elasticsearch](../../../../open-source/use-harness-open-source/pipelines-1/samples/elasticsearch.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for projects that have a Docker dependency.