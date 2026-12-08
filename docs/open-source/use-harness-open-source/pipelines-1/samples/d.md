---
title: "d"
path: /open-source/use-harness-open-source/pipelines-1/samples/d.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes `dub test` command to compile and test your code. These commands are executed inside a Docker container, downloaded at runtime from DockerHub.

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
     container: dlanguage/dmd
     script: dub test
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official dmd [images](https://hub.docker.com/r/dlanguage/dmd/), or your can bring your own.

| [Previous C\#](../../../../open-source/use-harness-open-source/pipelines-1/samples/csharp.md) | [Next Dart](../../../../open-source/use-harness-open-source/pipelines-1/samples/dart.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for D projects.