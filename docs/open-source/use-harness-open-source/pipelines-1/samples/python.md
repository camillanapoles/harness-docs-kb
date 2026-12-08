---
title: "python"
path: /open-source/use-harness-open-source/pipelines-1/samples/python.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes `pip install` and `pytest` commands. These commands are executed inside a Docker container, downloaded at runtime from DockerHub.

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
     container: python
     script: |-
      pip install -r requirements.txt
      pytest
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official python [images](https://hub.docker.com/r/_/python/), or you can bring your own.

## Test Multiple VersionsDirect link to heading(test-multiple-versions)

You can configure multiple, containerized steps to test against multiple versions of Python.

| [Previous Postgres](../../../../open-source/use-harness-open-source/pipelines-1/samples/postgres.md) | [Next R](../../../../open-source/use-harness-open-source/pipelines-1/samples/r.md) |

Last updated 2 months ago

Was this helpful?
```bash
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test 2
    type: run
    spec:
     container: python:2
     script: |-
      pip install -r requirements.txt
      pytest

   - name: test 3.3
    type: run
    spec:
     container: python:3.3
     script: |-
      pip install -r requirements.txt
      pytest

   - name: test 3.4
    type: run
    spec:
     container: python:3.4
     script: |-
      pip install -r requirements.txt
      pytest
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for Python projects.