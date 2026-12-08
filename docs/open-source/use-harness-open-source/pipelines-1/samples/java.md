---
title: "java"
path: /open-source/use-harness-open-source/pipelines-1/samples/java.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes `mvn install` and `mvn test` commands. These commands are executed inside a Docker container, downloaded at runtime from DockerHub.

```bash
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test
    type: run
    spec:
     container: maven:3-jdk-10
     script: |-
      mvn install -DskipTests=true -Dmaven.javadoc.skip=true -B -V
      mvn test -B
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official [maven](https://hub.docker.com/r/_/maven/) or [openjdk](https://hub.docker.com/r/_/openjdk/) images, or your can bring your own.

| [Previous Haxe](../../../../open-source/use-harness-open-source/pipelines-1/samples/haxe.md) | [Next Mariadb](../../../../open-source/use-harness-open-source/pipelines-1/samples/mariadb.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for Java projects.