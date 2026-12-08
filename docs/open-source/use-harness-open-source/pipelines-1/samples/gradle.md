---
title: "gradle"
path: /open-source/use-harness-open-source/pipelines-1/samples/gradle.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes `gradle assemble` and `gradle check` commands. These commands are executed inside a Docker container, downloaded at runtime from DockerHub.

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
     container: gradle:jdk10
     script: |-
      gradle assemble
      gradle check
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official gradle [images](https://hub.docker.com/r/_/gradle/), or your can bring your own.

| [Previous Go](../../../../open-source/use-harness-open-source/pipelines-1/samples/go.md) | [Next Groovy](../../../../open-source/use-harness-open-source/pipelines-1/samples/groovy.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for Gradle projects.