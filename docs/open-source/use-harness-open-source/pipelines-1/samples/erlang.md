---
title: "erlang"
path: /open-source/use-harness-open-source/pipelines-1/samples/erlang.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Build and TestDirect link to heading(build-and-test)

In the below example we demonstrate a pipeline that executes `rebar` commands. These commands are executed inside the Erlang Docker container, downloaded at runtime from DockerHub.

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
     container: erlang:21
     script: |-
      rebar get-deps
      rebar compile
      rebar skip_deps=true eunit
```
Please note that you can use any Docker image in your pipeline from any Docker registry. You can use the official Erlang [images](https://hub.docker.com/r/_/erlang/), or your can bring your own.

## Test Multiple VersionsDirect link to heading(test-multiple-versions)

You can configure multiple, containerized steps to test against multiple versions of Erlang.

| [Previous Elixir](../../../../open-source/use-harness-open-source/pipelines-1/samples/elixir.md) | [Next Go](../../../../open-source/use-harness-open-source/pipelines-1/samples/go.md) |

Last updated 2 months ago

Was this helpful?
```
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test 21
    type: run
    spec:
     container: erlang:21
     script: |-
      rebar get-deps
      rebar compile
      rebar skip_deps=true eunit

   - name: test 20
    type: run
    spec:
     container: erlang:20
     script: |-
      rebar get-deps
      rebar compile
      rebar skip_deps=true eunit
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for Erlang projects.