---
title: "conditions"
path: /open-source/use-harness-open-source/pipelines-1/conditions.md
depth: 3
in_degree: 5
out_degree: 5
images_b64: 0
---
## BranchDirect link to heading(branch)

Limit execution based on the target branch.

This pipeline runs the `build` step when the target branch is `main`, or starts with `feature/`.

This condition uses a regular expression to achieve the same behavior.

## EventDirect link to heading(event)

Limit execution based on the event.

This pipeline runs the `clean cache` step only for manually triggered pipelines.

## ReferenceDirect link to heading(reference)

Limit execution based on the git reference.

This pipeline runs the `build` step for branch names that start with `feature-`, or for tags.

## StatusDirect link to heading(status)

Limit execution based on the pipeline status.

This pipeline runs the `notify` step only when the `test` step fails.

This condition will always run the step.

| [Previous Vault](../../../open-source/use-harness-open-source/pipelines-1/samples/vault.md) | [Next Expressions](../../../open-source/use-harness-open-source/pipelines-1/expressions.md) |

Last updated 7 days ago

Was this helpful?
```bash
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test
    type: run
    when: |
     build.event == "pull_request"
     and
     build.target == "main"
    spec:
     container: ruby
     script: |-
      bundle install --jobs=3 --retry=3
      rake
```
```
    when: |
     build.event == "pull_request"
     and
     build.target != "main"
```
```
    when: build.action == "pullreq_created"
```
```
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: build
    type: run
    when: |
     build.target == "main"
     or
     build.target startsWith "feature/"
    spec:
     container: golang
     script: |-
      go build
      go test
```
```
    when: build.target matches "main|feature/.*"
```
```bash
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: clean cache
    type: run
    when: build.event == "manual"
    spec:
     container: node:18
     script: |-
      npm cache clean --force
```
```
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: build
    type: run
    when: |
     build.ref startsWith "refs/heads/feature-"
     or
     build.ref startsWith "refs/tags/"
    spec:
     container: golang
     script: |-
      go build
      go test
```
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
     container: gradle:jdk10
     script: |-
      gradle assemble
      gradle check

   - name: notify
    type: plugin
    when: failure()
    spec:
     name: slack
     inputs:
      webhook: ${{ secrets.get("slack_webhook") }}
```
```
    when: always()
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Conditions limit pipeline [step](../../../open-source/use-harness-open-source/pipelines-1/steps.md) execution at runtime. Harness Open Source sets [variables](../../../open-source/use-harness-open-source/pipelines-1/reference/expression-variables.md) that can be used in conditions.

Type

Operator

Comparison

`==`, `!=`

Logical

`not`, `and`, `or`

Regex

`matches`

String

`contains`, `startsWith`, `endsWith`

Syntax

`always()`

`failure()`

This pipeline runs the `test` step only for pull request where the is `main`.

This condition runs the step only when a pull request is created based on the [action](../../../open-source/use-harness-open-source/pipelines-1/reference/expression-variables.md#build.action.md).

Limit execution based on the .

Limit execution based on the .

Limit execution based on the git .

Conditions limit pipeline [step](../../../open-source/use-harness-open-source/pipelines-1/steps.md) execution at runtime. Harness Open Source sets variables that can be used in conditions.

Harness Open Source supports multiple pipelines per repository. Creating a pipeline per [trigger](../../../open-source/use-harness-open-source/pipelines-1/triggers.md) \(push, pull request, tag\) can reduce the need for conditions.

The following operators are supported:

`==`, `!=`

The following functions are supported:

This pipeline runs the `test` step only for pull request events where the target branch is `main`.

This condition runs the step for pull request events where the target branch is not `main`.

This condition runs the step only when a pull request is created based on the action.