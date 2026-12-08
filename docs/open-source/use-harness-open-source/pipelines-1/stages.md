---
title: "stages"
path: /open-source/use-harness-open-source/pipelines-1/stages.md
depth: 3
in_degree: 2
out_degree: 2
images_b64: 0
---
## SingleDirect link to heading(single)

This pipeline has one stage named `test`.

```bash
kind: pipeline
spec:
 stages:
 - name: test
  type: ci
  spec:
   steps:
   - name: rake
    type: run
    spec:
     container: ruby
     script: |-
      bundle install --jobs=3 --retry=3
      rake
```
## MultipleDirect link to heading(multiple)

Pipelines can contain multiple stages. The overall build status is determined by the successful completion of all stages.

Stages do not share state. It is not possible for two stages to access the same underlying file system or generated files.

This pipeline has two stages named `backend` and `frontend`.

| [Previous Secrets](../../../open-source/use-harness-open-source/pipelines-1/secrets.md) | [Next Steps](../../../open-source/use-harness-open-source/pipelines-1/steps.md) |

Last updated 2 months ago

Was this helpful?
```
kind: pipeline
spec:
 stages:
 - name: backend
  type: ci
  spec:
   steps:
   - name: go
    type: run
    spec:
     container: golang
     script: |-
      go build
      go test

 - name: frontend
  type: ci
  spec:
   steps:
   - name: node
    type: run
    spec:
     container: node
     script: |-
      npm install
      npm test
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A stage contains one or more [steps](../../../open-source/use-harness-open-source/pipelines-1/steps.md).