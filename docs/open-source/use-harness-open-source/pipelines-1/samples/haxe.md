---
title: "haxe"
path: /open-source/use-harness-open-source/pipelines-1/samples/haxe.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes `haxelib` and `haxe` commands. These commands are executed inside the haxe Docker container, downloaded at runtime from DockerHub.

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
     container: haxe
     script: |-
      haxelib install build.hxml
      haxe build.hxml
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official haxe [images](https://hub.docker.com/r/_/haxe/), or your can bring your own.

## Test Multiple VersionsDirect link to heading(test-multiple-versions)

You can configure multiple, containerized steps to test against multiple versions of Haxe.

| [Previous Haskell](../../../../open-source/use-harness-open-source/pipelines-1/samples/haskell.md) | [Next Java](../../../../open-source/use-harness-open-source/pipelines-1/samples/java.md) |

Last updated 2 months ago

Was this helpful?
```
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test 4.0
    type: run
    spec:
     container: haxe:4.0
     script: |-
      haxelib install build.hxml
      haxe build.hxml

   - name: test 3.4
    type: run
    spec:
     container: haxe:3.4
     script: |-
      haxelib install build.hxml
      haxe build.hxml
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for Haxe projects.