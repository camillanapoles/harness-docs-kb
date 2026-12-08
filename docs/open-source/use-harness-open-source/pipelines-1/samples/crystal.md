---
title: "crystal"
path: /open-source/use-harness-open-source/pipelines-1/samples/crystal.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes `shards install` and `crystal spec` commands. These commands are executed inside the crystal Docker container, downloaded at runtime from DockerHub.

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
     container: crystallang/crystal
     script: |-
      shards install
      crystal spec
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official crystal [images](https://hub.docker.com/r/crystallang/crystal/), or your can bring your own.

| [Previous Cpp](../../../../open-source/use-harness-open-source/pipelines-1/samples/cpp.md) | [Next C\#](../../../../open-source/use-harness-open-source/pipelines-1/samples/csharp.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for Crystal projects.