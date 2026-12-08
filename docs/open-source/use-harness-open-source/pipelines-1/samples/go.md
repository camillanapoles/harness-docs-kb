---
title: "go"
path: /open-source/use-harness-open-source/pipelines-1/samples/go.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes `go test` and `go build` commands. These commands are executed inside the golang Docker container, downloaded at runtime from DockerHub.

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
     container: golang
     script: |
      go build
      go test
```
## Test Multiple VersionsDirect link to heading(test-multiple-versions)

You can configure multiple, containerized steps to test against multiple versions of Go.

Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official golang [images](https://hub.docker.com/r/_/golang/), or your can bring your own.

| [Previous Erlang](../../../../open-source/use-harness-open-source/pipelines-1/samples/erlang.md) | [Next Gradle](../../../../open-source/use-harness-open-source/pipelines-1/samples/gradle.md) |

Last updated 2 months ago

Was this helpful?
```
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test 1.20
    type: run
    spec:
     container: golang:1.20
     script: |
      go build
      go test

   - name: test 1.21
    type: run
    spec:
     container: golang:1.21
     script: |
      go build
      go test
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for Go projects that use Go Modules.