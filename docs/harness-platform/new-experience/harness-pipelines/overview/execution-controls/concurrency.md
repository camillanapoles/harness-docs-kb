---
title: "concurrency"
path: /harness-platform/new-experience/harness-pipelines/overview/execution-controls/concurrency.md
depth: 5
in_degree: 5
out_degree: 3
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- What the `max-parallel` setting does and how it limits simultaneous strategy instances
- How to configure a concurrency limit in YAML alongside a matrix or loop strategy
- The behavioral difference between no limit, serial \(`max-parallel: 1`\), and N-parallel execution
* * *

## YAMLDirect link to heading(yaml)

Set `max-parallel` inside the `strategy` block:

```bash
stages:
 - name: deploy
  id: deploy
  strategy:
   matrix:
    region: [us-east-1, eu-west-1, ap-southeast-1, ap-northeast-1]
   max-parallel: 2
  steps:
   - name: deploy-region
    id: deploy_region
    run:
     script: echo "Deploying to ${{ matrix.region }}"
```
With `max-parallel: 2`, the four regions deploy in two waves: the first two start immediately, and the remaining two start only after one of the first two finishes.
* * *

## BehaviorDirect link to heading(behavior)

`max-parallel` value

Effect

Not set

All instances start at the same time

`1`

Instances run one at a time \(fully sequential\)

`N`

At most N instances run simultaneously; others are queued

`max-parallel` applies within a single stage's strategy. It does not affect concurrency between different stages in the pipeline.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Strategy](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md) to define matrix, repeat, or parallelism for a stage.
- Go to [Pipelines overview](../../../../../harness-platform/new-experience/harness-pipelines/overview.md) to review the pipeline model.

| [Previous Strategy](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md) | [Next On failure](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**Concurrency** controls how many instances run at the same time when a [strategy](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md) is applied to a stage or step. Without a concurrency limit, all instances start simultaneously. Setting a limit queues the remaining instances and releases them as running ones complete.

Use concurrency to:
- Avoid overwhelming a downstream service with simultaneous deploys
- Respect infrastructure quotas or rate limits
- Roll out changes progressively across environments or regions