---
title: "rust"
path: /open-source/use-harness-open-source/pipelines-1/samples/rust.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes `cargo build` and `cargo test` commands. These commands are executed inside the rust Docker container, downloaded at runtime from DockerHub.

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
     container: rust:1.30
     script: |-
      cargo build --verbose --all
      cargo test --verbose --all
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official rust [images](https://hub.docker.com/r/_/rust/), or your can bring your own.

## Test Multiple VersionsDirect link to heading(test-multiple-versions)

You can configure multiple, containerized steps to test against multiple versions of Rust.

| [Previous Ruby](../../../../open-source/use-harness-open-source/pipelines-1/samples/ruby.md) | [Next Swift](../../../../open-source/use-harness-open-source/pipelines-1/samples/swift.md) |

Last updated 2 months ago

Was this helpful?
```bash
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test 1.30
    type: run
    spec:
     container: rust:1.30
     script: |-
      cargo build --verbose --all
      cargo test --verbose --all

   - name: test 1.29
    type: run
    spec:
     container: rust:1.29
     script: |-
      cargo build --verbose --all
      cargo test --verbose --all
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for Rust projects.