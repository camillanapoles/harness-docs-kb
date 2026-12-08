---
title: "parallelism"
path: /open-source/use-harness-open-source/pipelines-1/parallelism.md
depth: 3
in_degree: 2
out_degree: 2
images_b64: 0
---
## Parallel stepsDirect link to heading(parallel-steps)

This pipeline executes `backend` and `frontend` steps in parallel, followed by a `notify` step.

```
kind: pipeline
spec:
 stages:
  - type: ci
   spec:
    steps:
     - type: parallel
      spec:
       steps:
        - name: backend
         type: run
         spec:
          container: golang
          script: |-
           go build
           go test

        - name: frontend
         type: run
         spec:
          container: node
          script: |-
           npm install
           npm test

     - name: notify
      type: plugin
      spec:
       name: slack
       inputs:
        webhook: ${{ secrets.get("slack_webhook") }}
```
| [Previous Matrix](../../../open-source/use-harness-open-source/pipelines-1/matrix.md) | [Next Secrets](../../../open-source/use-harness-open-source/pipelines-1/secrets.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Pipeline steps are executed sequentially by default. You can optionally run steps in parallel.