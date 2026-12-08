---
title: "task"
path: /open-source/use-harness-open-source/pipelines-1/samples/task.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
## Example Task fileDirect link to heading(example-task-file)

Here is an example `Taskfile.yml`.

```bash
version: '3'

tasks:

 first:
  cmds:
   - echo "this is the {{.TASK}} task"

 second:
  deps: [first]
  cmds:
   - echo "this is the {{.TASK}} task"

 third:
  cmds:
   - echo "this is the {{.TASK}} task"
```
The below examples assume this file is checked in to the root of your repository.

## Pipeline with one stepDirect link to heading(pipeline-with-one-step)

You can [install](https://taskfile.dev/installation/) Task and run `task` commands in a step.

## Pipeline with multiple stepsDirect link to heading(pipeline-with-multiple-steps)

If your pipeline has multiple steps, each step that runs tasks will need the `task` binary.

Here is a pipeline that installs the task binary to `./bin` in the workspace, then runs tasks in separate steps.

## Temporary volumeDirect link to heading(temporary-volume)

If you don't want to install the `task` binary in the workspace, you can install it in a temporary volume.

| [Previous Swift](../../../../open-source/use-harness-open-source/pipelines-1/samples/swift.md) | [Next Vault](../../../../open-source/use-harness-open-source/pipelines-1/samples/vault.md) |

Last updated 2 months ago

Was this helpful?
```bash
kind: pipeline
spec:
 stages:
  - name: task example
   type: ci
   spec:
    steps:
     - name: run tasks
      type: run
      spec:
       container: node:20
       script: |
        npm install -g @go-task/cli
        task second
        task third
```
```bash
kind: pipeline
spec:
 stages:
  - name: task example
   type: ci
   spec:
    steps:
     - name: install task
      type: run
      spec:
       container: alpine
       script: |
        apk add curl
        sh -c "$(curl --location https://taskfile.dev/install.sh)" -- -d
        ./bin/task --version

     - name: second task
      type: run
      spec:
       container: alpine
       script: |
        ./bin/task second

     - name: third task
      type: run
      spec:
       container: alpine
       script: |
        ./bin/task third
```
```bash
kind: pipeline
spec:
 stages:
  - name: task example
   type: ci
   spec:
    volumes:
     - name: shared
      type: temp
      spec: {}
    steps:
     - name: install task
      type: run
      spec:
       mount:
        - name: shared
         path: /shared
       container: alpine
       script: |
        apk add curl
        sh -c "$(curl --location https://taskfile.dev/install.sh)" -- -d -b /shared

     - name: task version
      type: run
      spec:
       mount:
        - name: shared
         path: /shared
       container: alpine
       script: |
        /shared/task --version
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide covers configuring continuous integration pipelines to use [Task](https://taskfile.dev/).