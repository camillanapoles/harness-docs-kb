---
title: "expressions"
path: /open-source/use-harness-open-source/pipelines-1/expressions.md
depth: 3
in_degree: 3
out_degree: 4
images_b64: 0
---
## VariablesDirect link to heading(variables)

Variables can be referenced throughout your pipeline with the expression syntax `${{ variable.name }}`.

This pipeline sends a message to slack containing the build number after the `test` step completes.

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
     container: maven:3-jdk-10
     script: |-
      mvn install -DskipTests=true -Dmaven.javadoc.skip=true -B -V

   - name: notify
    type: plugin
    spec:
     name: slack
     inputs:
      template: build number ${{ build.number }} completed
      webhook: ${{ secrets.get("slack_webhook") }}
```
This pipeline prints all files changed in the commit range based on the before and after commits.

| [Previous Conditions](../../../open-source/use-harness-open-source/pipelines-1/conditions.md) | [Next Matrix](../../../open-source/use-harness-open-source/pipelines-1/matrix.md) |

Last updated 7 days ago

Was this helpful?

```bash
kind: pipeline
spec:
 stages:
 - type: ci
  spec:
   steps:
   - name: print files changed
    type: run
    spec:
     container: alpine/git
     script: |-
      git diff --name-only ${{ build.before }}..${{ build.after }} > files_changed.txt

      for FILE in $(cat files_changed.txt); do
       echo $FILE was changed
      done
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Open Source provides [variables](../../../open-source/use-harness-open-source/pipelines-1/reference/expression-variables.md) that can be referenced in expressions and [conditions](../../../open-source/use-harness-open-source/pipelines-1/conditions.md). Expressions are also used to reference [secrets](../../../open-source/use-harness-open-source/pipelines-1/secrets.md).

This pipeline sends a message to slack containing the after the `test` step completes.

This pipeline prints all files changed in the commit range based on the and commits.

Expressions provide dynamic values to your pipeline at runtime.

Harness Open Source provides variables that can be referenced in expressions and [conditions](../../../open-source/use-harness-open-source/pipelines-1/conditions.md). Expressions are also used to reference [secrets](../../../open-source/use-harness-open-source/pipelines-1/secrets.md).