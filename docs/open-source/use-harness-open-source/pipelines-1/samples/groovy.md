---
title: "groovy"
path: /open-source/use-harness-open-source/pipelines-1/samples/groovy.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes `./gradlew assemble` and `./gradlew check` commands. These commands are executed inside a Docker container, downloaded at runtime from DockerHub.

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
     container: gradle:2.5-jdk8
     script: |-
      ./gradlew assemble
      ./gradlew check
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official groovy [images](https://hub.docker.com/r/_/groovy/), or your can bring your own.

| [Previous Gradle](../../../../open-source/use-harness-open-source/pipelines-1/samples/gradle.md) | [Next Haskell](../../../../open-source/use-harness-open-source/pipelines-1/samples/haskell.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for Groovy projects.