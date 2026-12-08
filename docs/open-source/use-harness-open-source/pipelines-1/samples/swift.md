---
title: "swift"
path: /open-source/use-harness-open-source/pipelines-1/samples/swift.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes the project unit tests with the `swift build` and `swift test` commands. These commands are executed inside a Docker container, downloaded at runtime from DockerHub.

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
     container: swift:4
     script: |-
      swift build
      swift test
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official swift [images](https://hub.docker.com/r/_/swift/), or your can bring your own.

## Test Multiple VersionsDirect link to heading(test-multiple-versions)

You can configure multiple, containerized steps to test against multiple versions of Swift.

| [Previous Rust](../../../../open-source/use-harness-open-source/pipelines-1/samples/rust.md) | [Next Task](../../../../open-source/use-harness-open-source/pipelines-1/samples/task.md) |

Last updated 2 months ago

Was this helpful?
```
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test 3
    type: run
    spec:
     container: swift:3
     script: |-
      swift build
      swift test

   - name: test 4
    type: run
    spec:
     container: swift:4
     script: |-
      swift build
      swift test
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for Swift projects.