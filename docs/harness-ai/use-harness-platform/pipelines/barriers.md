---
title: "Anti-pattern: barrier \"wall3\" is referenced in both normal and rollback steps"
path: /harness-ai/use-harness-platform/pipelines/barriers.md
depth: 3
in_degree: 7
out_degree: 8
images_b64: 0
---
# Anti-pattern: barrier "wall3" is referenced in both normal and rollback steps
pipeline:
stages:
  - parallel:
    - stage:
name: deploy
spec:
execution:
steps:
         - step:
type: Barrier
spec:
barrierRef: wall3 # normal flow
rollbackSteps:
         - step:
type: Barrier
spec:
barrierRef: wall3 # rollback flow -> cycle
    - stage:
name: deploy2
spec:
execution:
steps:
         - step:
type: Barrier
spec:
barrierRef: wall3 # normal flow
flowControl:
barriers:
   - identifier: wall3
```
```
# Corrected: use a dedicated reference for the rollback flow
flowControl:
barriers:
   - identifier: wall3      # normal flow
   - identifier: wall3_rollback  # rollback flow
# Set barrierRef: wall3_rollback in the rollback step so it no longer shares "wall3".
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

In complex pipelines that orchestrate interdependent services or components, you may need to coordinate the execution flow across different stages or step groups. For example, you might want to verify a group of services only after all of them are deployed successfully.

Harness provides **Barriers** to help with this kind of synchronization. A barrier pauses execution at defined points so that multiple parallel entities, such as stages or step groups, proceed only after all required parts reach the same barrier.

Barrier steps are only supported inside **Deploy** and **Custom** stage types.

## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to synchronize parallel execution
- How determines where barriers can be used
- How prevent deadlocks
- How affects pipeline execution
- How to use together
- How to to your pipeline
- How to within stages
- How to for different synchronization points
- How to that cause deadlocks
- versus other flow-control options
* * *

## Before you beginDirect link to heading(before-you-begin)

You need the following before you begin:
- **Harness project access**: You need View and Edit permissions on . An administrator must assign you a role that includes these permissions. Go to [RBAC in Harness](../../../harness-ai/use-harness-platform/platform-access-control.md) to configure these permissions.
- **Existing pipeline**: You need a pipeline with parallel stages or step groups to use barriers. Go to [Add a stage](../../../harness-ai/use-harness-platform/pipelines/add-a-stage.md) to add one.
* * *

## How barriers workDirect link to heading(how-barriers-work)

Barriers follow these rules:
- A barrier synchronizes two or more stages or step groups that use the same **Barrier Reference** and can execute concurrently.
- All participating stages or step groups must reach the barrier before any of them can proceed.
- If a participating stage or step group fails before reaching the barrier, the other participants are signaled to fail.
- If a participant does not reach the barrier before the timeout, the barrier fails.
- Each affected stage or step group follows its configured failure strategy.

Barriers are scoped to a single pipeline by default. Barriers can also synchronize stages across parent and child pipelines when the `PIPE_BARRIERS_FOR_CHAINED_PIPELINES` feature flag is enabled. Contact [Harness Support](mailto:support@harness.io) to enable the feature.

### Barrier scopeDirect link to heading(barrier-scope)

Barriers are scoped to a pipeline. The same barrier reference can be used by multiple stages or step groups within the same pipeline to synchronize execution. A barrier reference cannot normally be used across separate pipelines. For example, a barrier created in one pipeline cannot be referenced by a stage in another pipeline.

Barriers can also be used across parent and child pipelines when the feature for chained pipelines is enabled. Go to [Pipeline chaining in Harness](../../../harness-ai/use-harness-platform/pipelines/pipeline-chaining.md) to configure chained pipelines.

This is especially useful because your pipelines can coordinate execution flows both within a single pipeline and across pipeline hierarchies.

### Barrier synchronization requirementsDirect link to heading(barrier-synchronization-requirements)

A barrier only synchronizes execution when the related stages or step groups can reach the barrier concurrently.

Do not use the same Barrier Reference in sequential stages or step groups. The first stage or step group waits at the barrier for a later one, but the later one cannot start until the first stage completes, resulting in a deadlock.

### Barrier failure behaviorDirect link to heading(barrier-failure-behavior)

If a stage or step group fails before reaching a shared barrier, the other stages or step groups waiting at the barrier are also signaled to fail. Each affected stage or step group follows its configured failure strategy.

If a stage or step group does not reach the barrier before the barrier timeout expires, the barrier is considered failed and execution fails according to the configured failure strategy.
* * *

## When to use barriersDirect link to heading(when-to-use-barriers)

Use barriers when you need to synchronize execution at parallel stages or step groups at a specific point in a pipeline.

For example, if multiple services are deployed in parallel and a verification step should run only after all deployments reach a specific point, use a barrier to synchronize them.

Use other flow-control options for different requirements:
- **Barriers**: Synchronize parallel stages or step groups within a pipeline.
- **Resource Constraints**: Prevent simultaneous deployments to the same service or infrastructure combination.
- **Queue steps**: Control the execution order of pipeline executions that share a resource key.
* * *

## Barrier synchronization exampleDirect link to heading(barrier-synchronization-example)

Here is a visualization of how barriers synchronize parallel stages:
- **Stage A** and **Stage B** both wait at **Barrier X** and proceed only when both reach it.
- **Stage B** and **Stage C** both wait at **Barrier Y** and proceed together once both are ready.

This allows you to control complex coordination logic within a pipeline without resorting to manual delays or checks.
* * *

## Add a barrierDirect link to heading(add-a-barrier)

A barrier is a name added in a pipeline's **Flow Control** settings.

Perform the following steps to add a barrier:
1. In your pipeline, select **Flow Control**.
2. In **Flow Control**, select **Add Barrier**.
3. In **Barrier Name**, enter a unique name, and then click outside of the settings. The barrier is created.

Next, select the name using the **Barrier** step in the stages where you want to synchronize.
* * *

## Use a barrier in a stepDirect link to heading(use-a-barrier-in-a-step)

Perform the following steps to apply a barrier:
1. In your stage, under **Execution**, select **Add Step**, and then select **Barrier**.
2. Enter a name for the step.
3. In **Timeout**, enter the timeout period in milliseconds. For example, `600000` milliseconds is 10 minutes. The timeout period determines how long each stage with a barrier must wait for the other stages to reach the barrier point. When the timeout expires, it is considered a deployment failure.
4. Barrier timeouts are not hard timeouts. A barrier can fail anytime between the timeout value and `timeout + 1 minute`.
5. In **Barrier Reference**, select the name of an existing barrier.
6. Select **Apply Changes**.
* * *

### Use multiple barriers in a stage or step groupDirect link to heading(use-multiple-barriers-in-a-stage-or-step-group)

You can add multiple Barrier steps to the same stage or step group. Each Barrier step in the same stage or step group must use a different **Barrier Reference**.

For example, a stage can use one barrier to synchronize deployment steps and another barrier to synchronize verification steps later in the same stage.

Use the same Barrier Reference across different parallel stages or step groups that should synchronize at a particular point.
* * *

## Barriers and looping strategiesDirect link to heading(barriers-and-looping-strategies)

Barriers are supported in all looping strategies. You can use them when [repeating stages, looping, or in matrices](../../../harness-ai/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md), or when using multi-service or multi-environment stages.

### Important considerations for looping strategiesDirect link to heading(important-considerations-for-looping-strategies)

When using barriers with looping strategies:
- Use the same **Barrier Reference** for all looped stages or step groups that need to synchronize, so that all of them execute up to the Barrier step and then continue or fail together.
- When a looping strategy that contains a barrier also sets `maxConcurrency`, Harness limits the barrier to the number of iterations that actually run concurrently, so the barrier only waits on the iterations that are running. This prevents the deadlock that would otherwise occur if the barrier waited on iterations that are still queued behind the concurrency limit.
- For multi-service deployments, enable **Deploy Services in Parallel** so all participating stages can reach the barrier, instead of the pipeline waiting for one stage to complete before starting the next.
- A barrier can synchronize multiple groups of looped stages or a single stage group with looped stages, as long as the participating executions use the same Barrier Reference. This applies even if one group starts later than another.
- Barriers are also supported across child pipelines. A parent pipeline can define and use a barrier, and any child pipeline can reference and synchronize using the same barrier.
* * *

## Avoid rollback barrier cyclesDirect link to heading(avoid-rollback-barrier-cycles)

Do not reuse the same **Barrier Reference** in both the normal execution flow and a rollback section. A barrier waits for every position that shares its reference, including any position in a rollback section. Because rollback steps run only when the normal flow fails, that rollback position never arrives during a successful run. Following the barrier failure behavior described earlier, the barrier fails once its timeout expires, and the affected stages follow their configured failure strategy, even though the deployment itself completed successfully.

For example, if the reference `wall3` is used in the normal steps of two parallel stages and also in the rollback steps of one stage, the two normal-flow positions reach the barrier and wait for the rollback position. The rollback position does not execute unless the stage fails, so the barrier eventually times out.

To synchronize a rollback flow, use a dedicated barrier reference for rollback instead of the one used in the normal flow.

Barrier reference cycle \(anti-pattern\) and the corrected configuration
* * *

## Next stepsDirect link to heading(next-steps)
- [DAG pipelines](../../../harness-ai/use-harness-platform/pipelines/dag-pipelines.md): Create pipelines with directed acyclic graph dependencies for complex orchestration.
- [Pipeline chaining in Harness](../../../harness-ai/use-harness-platform/pipelines/pipeline-chaining.md): Chain pipelines together and use barriers across parent and child pipelines.
- [Synchronize deployments using barriers](../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/flow-control/synchronize-deployments-using-barriers.md): Advanced deployment synchronization patterns.

| [Previous Pipeline execution graph API](../../../harness-ai/use-harness-platform/pipelines/pipeline-execution-graph.md) | [Next Execution history and logs](../../../harness-ai/use-harness-platform/pipelines/executions-and-logs.md) |

Last updated 1 month ago

Was this helpful?
```