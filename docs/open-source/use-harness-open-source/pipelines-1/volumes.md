---
title: "volumes"
path: /open-source/use-harness-open-source/pipelines-1/volumes.md
depth: 3
in_degree: 3
out_degree: 3
images_b64: 0
---
## Temporary VolumesDirect link to heading(temporary-volumes)

Temporary mounts are docker volumes that are created before the pipeline starts and destroyed when the pipeline completes. This can be used to share files or folders among pipeline steps.

```
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   volumes:
   - name: cache
    spec: {}
    type: temp
   steps:
   - name: test
    type: run
    spec:
     container: golang
     mount:
     - name: cache
      path: /go
     script: |-
      go install
      go test
   - name: build
    type: run
    spec:
     container: golang
     mount:
     - name: cache
      path: /go
     script: |-
      go build
```
| [Previous Variables](../../../open-source/use-harness-open-source/pipelines-1/variables.md) | [Next Reference](../../../open-source/use-harness-open-source/pipelines-1/reference.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Pipeline steps can mount various [volumes](../../../open-source/use-harness-open-source/pipelines-1/reference/volume.md) types into the running container.

Pipeline steps can mount various volumes types into the running container.