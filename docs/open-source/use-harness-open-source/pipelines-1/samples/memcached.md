---
title: "memcached"
path: /open-source/use-harness-open-source/pipelines-1/samples/memcached.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Basic ExampleDirect link to heading(basic-example)

In the below example we demonstrate a pipeline that launches Memcached as a background step. The memecache server will be available at `cache:11211`, where the hostname matches the background step name.

```bash
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: cache
    type: background
    spec:
     container: memcached:alpine
     args:
     - -vv
   - name: test
    type: run
    spec:
     container: ubuntu
     script: |-
      apt-get update -qq
      apt-get install -y -qq telnet > /dev/null
      (sleep 1; echo "stats"; sleep 2; echo "quit";) | telnet cache 11211 || true
```
| [Previous Maven](../../../../open-source/use-harness-open-source/pipelines-1/samples/maven.md) | [Next Mongodb](../../../../open-source/use-harness-open-source/pipelines-1/samples/mongodb.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines for projects that have a Memcached dependency.