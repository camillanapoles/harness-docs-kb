---
title: "haskell"
path: /open-source/use-harness-open-source/pipelines-1/samples/haskell.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes `cabal` commands. These commands are executed inside the Haskell Docker container, downloaded at runtime from DockerHub.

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
     container: haskell
     script: |-
      cabal install --only-dependencies --enable-tests
      cabal configure --enable-tests
      cabal build
      cabal test
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official Haskell [images](https://hub.docker.com/r/_/haskell/), or your can bring your own.

## Test Multiple VersionsDirect link to heading(test-multiple-versions)

You can configure multiple, containerized steps to test against multiple versions of Haskell.

| [Previous Groovy](../../../../open-source/use-harness-open-source/pipelines-1/samples/groovy.md) | [Next Haxe](../../../../open-source/use-harness-open-source/pipelines-1/samples/haxe.md) |

Last updated 2 months ago

Was this helpful?
```bash
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test 8
    type: run
    spec:
     container: haskell:8
     script: |-
      cabal install --only-dependencies --enable-tests
      cabal configure --enable-tests
      cabal build
      cabal test

   - name: test 7
    type: run
    spec:
     container: haskell:7
     script: |-
      cabal install --only-dependencies --enable-tests
      cabal configure --enable-tests
      cabal build
      cabal test
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for Haskell projects.