---
title: "csharp"
path: /open-source/use-harness-open-source/pipelines-1/samples/csharp.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes `dotnet publish` and `dotnet test` commands. These commands are executed inside a Docker container, downloaded at runtime from DockerHub.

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
     container: mcr.microsoft.com/dotnet/sdk:6.0
     script: |-
      dotnet build
      dotnet test
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official [dotnet sdk](https://hub.docker.com/_/microsoft-dotnet-sdk/) or [aspnet](https://hub.docker.com/_/microsoft-dotnet-aspnet/) images, or your can bring your own.

| [Previous Crystal](../../../../open-source/use-harness-open-source/pipelines-1/samples/crystal.md) | [Next D](../../../../open-source/use-harness-open-source/pipelines-1/samples/d.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for C\# projects.