---
title: "run-stages-in-parallel"
path: /harness-ai/use-harness-platform/pipelines/looping-strategies/run-stages-in-parallel.md
depth: 4
in_degree: 4
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to in preparation for parallel execution.
- How to using the Visual editor or YAML editor.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Pipeline access**: You need View or Execute permissions on pipelines. Go to [RBAC in Harness](../../../../harness-ai/use-harness-platform/platform-access-control.md) to review the permissions model.
- **Pipeline basics**: You should understand stages and how to add them. Go to [Add a stage](../../../../harness-ai/use-harness-platform/pipelines/add-a-stage.md) to add stages to your pipeline.
* * *

## Add stages to your pipelineDirect link to heading(add-stages-to-your-pipeline)

Before you can run stages in parallel, you must [add stages](../../../../harness-ai/use-harness-platform/pipelines/add-a-stage.md) to your pipeline. Each stage represents a logical unit of work \(for example, a build stage, test stage, or deployment stage\).

Add at least two stages to your pipeline that you want to run concurrently.
* * *

## Arrange stages in parallelDirect link to heading(arrange-stages-in-parallel)

After adding stages to your pipeline, arrange them to run in parallel using either the Visual editor or YAML editor.

In the Visual editor, drag and drop stages to arrange them in parallel.

In the YAML editor, indent the stages under a `parallel` flag.
* * *

## Parallel stages executionDirect link to heading(parallel-stages-execution)

When you arrange stages in parallel and run the pipeline, all stages in the parallel group start executing at the same time. The pipeline waits for all parallel stages to complete before moving to the next stage or stage group.

**Execution behavior:**
- **Concurrent start**: All stages in a parallel group begin execution simultaneously, regardless of the number of stages.
- **Independent execution**: Each parallel stage executes independently. One stage does not wait for another unless there is a resource constraint \(common in deployment stages\).
- **Pipeline progression**: The pipeline moves to the next stage or stage group only after all parallel stages complete. If any parallel stage fails, the pipeline's failure strategy determines whether the pipeline continues or stops.
- **Resource usage**: Parallel stages consume resources concurrently. Ensure your infrastructure has sufficient capacity to handle the parallel workload. Go to [Looping strategy best practices](../../../../harness-ai/use-harness-platform/pipelines/looping-strategies/best-practices-for-looping-strategies.md) to plan resource usage for parallel execution.

**Example execution order:**

If you have stages A, B, C in parallel, followed by stage D:
1. Stages A, B, and C all start at the same time.
2. The pipeline waits for A, B, and C to all complete.
3. Stage D starts only after A, B, and C have all finished.

The total execution time is determined by the slowest stage in the parallel group, not the sum of all stage execution times.

**Resource constraints in deployment stages**

In Continuous Delivery \(CD\), a [resource constraint](../../../../docs/continuous-delivery/manage-deployments/deployment-resource-constraints.md) step is added to every stage automatically to prevent using two infrastructures simultaneously. As a result, one parallel stage executes first. Once the execution of the first stage finishes, the other stage or stages start.

You can [deploy multiple services to multiple environments in a single deployment stage](../../../../docs/continuous-delivery/x-platform-cd-features/advanced/multiserv-multienv.md). However, running multi-service stages in parallel deploys each service to each environment in parallel. This can become complicated. For such use cases, Harness recommends using separate stages.
* * *

## Next stepsDirect link to heading(next-steps)
- [Looping strategies](../../../../harness-ai/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md): Use matrix, parallelism, and repeat strategies to run stages or steps multiple times with different inputs.
- [Looping strategy best practices](../../../../harness-ai/use-harness-platform/pipelines/looping-strategies/best-practices-for-looping-strategies.md): Plan resource usage and avoid common pitfalls when implementing parallel execution.
- [Add a stage](../../../../harness-ai/use-harness-platform/pipelines/add-a-stage.md): Create and configure pipeline stages.

| [Previous Matrix strategy examples](../../../../harness-ai/use-harness-platform/pipelines/looping-strategies/additional-matrix-examples.md) | [Next Run specific stages](../../../../harness-ai/use-harness-platform/pipelines/run-specific-stage-in-pipeline.md) |

Last updated 1 month ago

Was this helpful?
```
stages:
  - parallel: ## Stages indented under this flag will run in parallel.
    - stage:
     ...
    - stage:
     ...
  - stage: ## This stage is not in the parallel group.
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can run multiple stages in parallel when your pipeline needs to perform independent operations concurrently. Parallel stage execution can reduce overall pipeline run time by allowing multiple stages to run simultaneously.

**Parallel stage limit**

The maximum number of stages that can be run in parallel is 256.

Common use cases include the following:
- : Run builds and tests in parallel to speed up the integration process, reduce test execution time, and provide faster feedback to developers.
- : Run deployments in parallel to reduce deployment time and improve operational efficiency.
- [Infrastructure as Code \(IaC\)](https://www.harness.io/products/infrastructure-as-code-management): Run IaC operations in parallel to accelerate resource provisioning and improve infrastructure scalability.