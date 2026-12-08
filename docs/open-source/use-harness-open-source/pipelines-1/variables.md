---
title: "variables"
path: /open-source/use-harness-open-source/pipelines-1/variables.md
depth: 3
in_degree: 3
out_degree: 6
images_b64: 0
---
## PipelineDirect link to heading(pipeline)

Pipeline environment variables are available to all run steps in your pipeline.

```
kind: pipeline
spec:
 options:
  envs:
   GOOS: linux
   GOARCH: amd64
 stages:
 - type: ci
  spec:
   steps:
   - name: test 1.20
    type: run
    spec:
     container: golang:1.20
     script: |
      go build
      go test

   - name: test 1.21
    type: run
    spec:
     container: golang:1.21
     script: |
      go build
      go test
```
## StageDirect link to heading(stage)

Stage environment variables are available to all run steps in the stage.

## StepDirect link to heading(step)

Run step environment variables are only available to the step.

Background steps also support environment variables.

| [Previous Triggers](../../../open-source/use-harness-open-source/pipelines-1/triggers.md) | [Next Volumes](../../../open-source/use-harness-open-source/pipelines-1/volumes.md) |

Last updated 7 days ago

Was this helpful?
```
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   envs:
    GOOS: linux
    GOARCH: amd64
   steps:
   - name: test 1.20
    type: run
    spec:
     container: golang:1.20
     script: |
      go build
      go test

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
container: golang
envs:
GOOS: linux
GOARCH: amd64
script: |
go build
go test
```
```bash
kind: pipeline
spec:
stages:
 - type: ci
spec:
steps:
   - name: database
type: background
spec:
container: mariadb
envs:
MYSQL_ALLOW_EMPTY_PASSWORD: "yes"
MYSQL_DATABASE: test

   - name: test
type: run
spec:
container: mariadb
script: |-
sleep 15
mariadb -u root -h database --execute="SELECT VERSION();"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

[Pipeline](../../../open-source/use-harness-open-source/pipelines-1/reference/pipeline-options.md) environment variables are available to all run steps in your pipeline.

[Stage](../../../open-source/use-harness-open-source/pipelines-1/reference/stage-type-ci.md) environment variables are available to all run steps in the stage.

[Run step](../../../open-source/use-harness-open-source/pipelines-1/reference/step-run.md) environment variables are only available to the step.

[Background steps](../../../open-source/use-harness-open-source/pipelines-1/reference/step-background.md) also support environment variables.

Variables can be set at , and levels.

The order of precedence for environment variables with the same name is step > stage > pipeline.