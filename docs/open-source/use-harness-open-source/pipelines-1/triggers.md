---
title: "triggers"
path: /open-source/use-harness-open-source/pipelines-1/triggers.md
depth: 3
in_degree: 5
out_degree: 4
images_b64: 0
---
## Create a triggerDirect link to heading(create-a-trigger)
1. Navigate to your pipeline, then select **Pipeline Settings**
2. Open the **Triggers** tab and select **New Trigger**
3. Give the trigger a name and select your desired trigger options
4. Select **Create**

Your trigger will appear in the list.

## ConditionsDirect link to heading(conditions)

By default, all steps in your pipeline will run when triggered. You can limit pipeline step execution at runtime with [conditions](../../../open-source/use-harness-open-source/pipelines-1/conditions.md).

Harness Open Source supports multiple pipelines per repository. Creating a pipeline per trigger event \(push, pull request, tag\) can reduce the need for conditions.

This pipeline runs the `test` step only for pull request events.

```
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test
    type: run
    when: build.event == "pull_request"
    spec:
     container: golang
     script: |-
      go build
      go test
```
This pipeline runs the `test` step only for pull request created actions.

| [Previous Run](../../../open-source/use-harness-open-source/pipelines-1/steps/run.md) | [Next Variables](../../../open-source/use-harness-open-source/pipelines-1/variables.md) |

Last updated 7 days ago

Was this helpful?
```
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: test
    type: run
    when: build.action == "pullreq_created"
    spec:
     container: golang
     script: |-
      go build
      go test
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This pipeline runs the `test` step only for pull request [events](../../../open-source/use-harness-open-source/pipelines-1/reference/expression-variables.md).

This pipeline runs the `test` step only for pull request created [actions](../../../open-source/use-harness-open-source/pipelines-1/reference/expression-variables.md).

When code is pushed to a repository, a pull request is opened, or a tag is created, Harness Open Source can automatically trigger pipeline execution.

When creating a pipeline, Harness Open Source automatically creates a default trigger for you. You can customize this trigger, or create additional triggers.