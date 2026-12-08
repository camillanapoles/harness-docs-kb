---
title: "node"
path: /open-source/use-harness-open-source/pipelines-1/samples/node.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes `npm install` and `npm test` commands. These commands are executed inside the node Docker container, downloaded at runtime from DockerHub.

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
     container: node
     script: |-
      npm install
      npm test
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official node [images](https://hub.docker.com/r/_/node/), or your can bring your own.

## Test Multiple VersionsDirect link to heading(test-multiple-versions)

You can configure multiple, containerized steps to test against multiple versions of Node.

| [Previous Nats](../../../../open-source/use-harness-open-source/pipelines-1/samples/nats.md) | [Next Opentofu](../../../../open-source/use-harness-open-source/pipelines-1/samples/opentofu.md) |

Last updated 2 months ago

Was this helpful?
```
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test 6
    type: run
    spec:
     container: node:6
     script: |-
      npm install
      npm test

   - name: test 8
    type: run
    spec:
     container: node:8
     script: |-
      npm install
      npm test
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for Node projects.