---
title: "cpp"
path: /open-source/use-harness-open-source/pipelines-1/samples/cpp.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes `make` and `make test` commands. These commands are executed inside the gcc Docker container, downloaded at runtime from DockerHub.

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
     container: gcc
     script: |-
      ./configure
      make
      make test
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official gcc [images](https://hub.docker.com/r/_/gcc/), or your can bring your own.

| [Previous Couchdb](../../../../open-source/use-harness-open-source/pipelines-1/samples/couchdb.md) | [Next Crystal](../../../../open-source/use-harness-open-source/pipelines-1/samples/crystal.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for C\+\+ projects.