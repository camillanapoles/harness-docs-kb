---
title: "elixir"
path: /open-source/use-harness-open-source/pipelines-1/samples/elixir.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes a series of `mix` commands. These commands are executed inside the Elixir Docker container, downloaded at runtime from DockerHub.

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
     container: elixir:1.5
     script: |-
      mix local.rebar --force
      mix local.hex --force
      mix deps.get
      mix test
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official Elixir [images](https://hub.docker.com/r/_/elixir/), or your can bring your own.

## Test Multiple VersionsDirect link to heading(test-multiple-versions)

You can configure multiple, containerized steps to test against multiple versions of Elixir.

| [Previous Elasticsearch](../../../../open-source/use-harness-open-source/pipelines-1/samples/elasticsearch.md) | [Next Erlang](../../../../open-source/use-harness-open-source/pipelines-1/samples/erlang.md) |

Last updated 2 months ago

Was this helpful?
```bash
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test 1.5
    type: run
    spec:
     container: elixir:1.5
     script: |-
      mix local.rebar --force
      mix local.hex --force
      mix deps.get
      mix test

   - name: test 1.4
    type: run
    spec:
     container: elixir:1.4
     script: |-
      mix local.rebar --force
      mix local.hex --force
      mix deps.get
      mix test
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for Elixir projects.