---
title: "dart"
path: /open-source/use-harness-open-source/pipelines-1/samples/dart.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes `pub get` and `pub run test` commands. These commands are executed inside the dart Docker container, downloaded at runtime from DockerHub.

```
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test
    type: run
    spec:
     container: google/dart
     script: |-
      pub get
      pub run test
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official Dart [images](https://hub.docker.com/r/google/dart/), or your can bring your own.

| [Previous D](../../../../open-source/use-harness-open-source/pipelines-1/samples/d.md) | [Next Docker \(dind\)](../../../../open-source/use-harness-open-source/pipelines-1/samples/docker_dind.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for Dart projects.