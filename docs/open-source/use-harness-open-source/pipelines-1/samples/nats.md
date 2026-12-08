---
title: "nats"
path: /open-source/use-harness-open-source/pipelines-1/samples/nats.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Basic ExampleDirect link to heading(basic-example)

In the below example we demonstrate a pipeline that launches Nats as a background step. The nats service will be available at `nats:4222`, where the hostname matches the background step name.

```bash
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: nats
    type: background
    spec:
     container: nats:1.3.0
   - name: test
    type: run
    spec:
     container: ruby:2
     script: |-
      gem install nats
      nats-pub -s tcp://nats greeting 'hello'
      nats-pub -s tcp://nats greeting 'world'
```
| [Previous Mysql](../../../../open-source/use-harness-open-source/pipelines-1/samples/mysql.md) | [Next Node](../../../../open-source/use-harness-open-source/pipelines-1/samples/node.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for projects that have a Nats dependency.