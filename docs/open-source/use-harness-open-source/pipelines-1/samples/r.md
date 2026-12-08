---
title: "r"
path: /open-source/use-harness-open-source/pipelines-1/samples/r.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes `R` commands to install dependencies and compile code. These commands are executed inside the r-base Docker container, downloaded at runtime from DockerHub.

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
     container: r-base
     script: |-
      R -e 'install.packages(c("package1","package2"))'
      R CMD build .
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official r-base [images](https://hub.docker.com/r/_/r-base/), or your can bring your own.

| [Previous Python](../../../../open-source/use-harness-open-source/pipelines-1/samples/python.md) | [Next Redis](../../../../open-source/use-harness-open-source/pipelines-1/samples/redis.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for R projects.