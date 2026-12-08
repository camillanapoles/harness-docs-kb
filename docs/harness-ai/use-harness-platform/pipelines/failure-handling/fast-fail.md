---
title: "fast-fail"
path: /harness-ai/use-harness-platform/pipelines/failure-handling/fast-fail.md
depth: 4
in_degree: 3
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- Understand and when to use it.
- How to in your pipeline failure strategy.
- How and parallel execution behavior.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Feature flag required**: This feature requires the `PIPE_FAIL_ALL_FAILURE_STRATEGY` feature flag. Contact [Harness Support](mailto:support@harness.io) to enable this feature flag.
- **Pipeline permissions**: You must have Edit permissions on pipelines to configure failure strategies. Go to [Manage roles](../../../../harness-ai/use-harness-platform/platform-access-control/add-manage-roles.md) to assign the required permissions.

**Supported step types**

This feature is only supported for deployment steps, such as Helm deploy step, Amazon Auto Scaling Group \(ASG\) Deploy steps, Kubernetes deploy, and GitOps Sync steps.

It is not supported for other step types including Verify steps, Approval steps, and other non-deployment steps.
* * *

## Fail fast behaviorDirect link to heading(fail-fast-behavior)

When fail fast is enabled, if any step or stage in a parallel group fails, the pipeline immediately:
- Fails without waiting for the remaining steps to complete.
- Triggers the configured failure strategy, such as pipeline rollback.

This is particularly useful in scenarios where early failures should halt the entire rollout.
* * *

## Configure fail fastDirect link to heading(configure-fail-fast)

**YAML configuration only**

Fail fast is configured through YAML only. There is no UI option to enable this feature. You must edit your pipeline YAML directly.

To enable fail fast behavior, add `failAll: true` to the failure strategy at stage level.

The following YAML example shows a failure strategy with fail fast enabled:
* * *

## Fail fast with matrix iterationsDirect link to heading(fail-fast-with-matrix-iterations)

`failAll: true` also applies when the failing stage uses a . When one matrix iteration fails, Harness triggers the configured failure strategy for the stage, for example rolling back through **PipelineRollback**.

`failAll: true` does not cancel matrix iterations that are already running. Iterations that have started continue to completion; only iterations that have not started yet are skipped. This matches the general parallel-execution behavior described in : already-started deployments in a parallel group cannot be stopped, even when a failure occurs elsewhere in the group.

Once every iteration reaches a terminal state, the configured failure strategy runs once for the stage, for example a single **PipelineRollback** that rolls back all matrix iterations together.
* * *

## Next stepsDirect link to heading(next-steps)
- [Define a failure strategy on stages and steps](../../../../harness-ai/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md): Learn about other failure strategy actions available for stages and steps.
- [Rollback pipelines](../../../../harness-ai/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-for-pipelines.md): Review pipeline rollback failure strategies.

| [Previous Timeout settings](../../../../harness-ai/use-harness-platform/pipelines/failure-handling/timeout-settings.md) | [Next Conditional executions for stages and steps](../../../../harness-ai/use-harness-platform/pipelines/step-skip-condition-settings.md) |

Last updated 1 month ago

Was this helpful?
```
failureStrategies:
 - onFailure:
   errors:
    - AllErrors
   action:
    type: PipelineRollback
    spec:
     failAll: true
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

In traditional deployments, Harness waits for all steps or stages to complete before determining pipeline status. This can be inefficient when an early failure is enough to trigger rollback.

Harness supports fail fast behavior, which immediately fails the pipeline and triggers the configured failure strategy when any step or stage in a parallel group fails.