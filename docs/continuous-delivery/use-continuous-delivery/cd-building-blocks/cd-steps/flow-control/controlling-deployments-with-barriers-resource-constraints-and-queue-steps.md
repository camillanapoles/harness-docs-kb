---
title: "controlling-deployments-with-barriers-resource-constraints-and-queue-steps"
path: /continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/flow-control/controlling-deployments-with-barriers-resource-constraints-and-queue-steps.md
depth: 5
in_degree: 1
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to use a to hold parallel stages or step groups until each one reaches the Barrier
- How to use so two deployments do not use the same service and infrastructure at the same time
- How to use a to queue pipeline executions that share a resource key
- How to for the deployment you need to coordinate
* * *

## Before you beginDirect link to heading(before-you-begin)

Use the topic for the control you plan to add:
- **Barriers**: Go to [Synchronize parallel stages and step groups using Barriers](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/flow-control/synchronize-deployments-using-barriers.md) to add a Barrier in one pipeline.
- **Resource Constraints**: Go to [Pipeline resource constraints](../../../../../continuous-delivery/use-continuous-delivery/manage-deployments/deployment-resource-constraints.md) to review the default constraint on a service and infrastructure.
- **Queue steps**: Go to [Control resource usage with Queue steps](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/flow-control/control-resource-usage-with-queue-steps.md) to add a Queue step and set its resource key.
* * *

## Control option definitionsDirect link to heading(control-option-definitions)

The following options control how deployments use resources.

### BarriersDirect link to heading(barriers)

Barriers synchronize stages and [step groups](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/step-groups.md) of a pipeline that run in parallel. A Barrier holds one stage or step group until another stage or step group reaches a specific point.

For more information, go to [Synchronize parallel stages and step groups using Barriers](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/flow-control/synchronize-deployments-using-barriers.md).

**Pipeline scope**

Barriers are scoped to the pipeline. You can use the same Barrier only within the same pipeline. If you add a **Barrier Name** from one pipeline into the Barrier step in another pipeline, it does not work.

### Resource constraintsDirect link to heading(resource-constraints)

Resource Constraints protect capacity limits by preventing simultaneous deployments to the same service \+ infrastructure combination. The service \+ infrastructure combination acts as a fixed key.

Resource Constraints are added to every stage by default. You can disable them in a stage's **Infrastructure** settings by enabling **Allow simultaneous deployments on the same infrastructure**.

For more information, go to [Pipeline resource constraints](../../../../../continuous-delivery/use-continuous-delivery/manage-deployments/deployment-resource-constraints.md).

**Custom stages**

The automatic **Resource Constraints** setting does not apply to . **Resource Constraints** apply to a combination of service \+ infrastructure, and Custom stages have no services or infrastructures. You can use Barriers and Queue steps in any stage type.

### Queue stepsDirect link to heading(queue-steps)

Queue steps synchronize pipeline executions. They queue pipelines that use a custom key.

Multiple deployments are queued so that one deployment completes before other deployments with the same key can proceed.

For more information, go to [Control resource usage with Queue steps](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/flow-control/control-resource-usage-with-queue-steps.md).

**Account scope**

Queue steps are scoped to your entire Harness account.

If Queue steps with the same resource key exist in pipelines in projects A and B, and the pipeline in project A is running, the pipeline in project B is queued until the pipeline in project A is completed.
* * *

## Best practicesDirect link to heading(best-practices)

Use these practices to choose a resource control:
- **Barriers**: Use a Barrier when you want to coordinate the timing of different components' deployments with stages or step groups that run in parallel in the same pipeline. For example, the pipeline runs stages A and B in parallel, and a database migration in stage A must complete before a deployment in stage B. Place a Barrier step after the migration in stage A and before the deployment step in stage B.
- **Resource Constraints**: Use Resource Constraints when you want to prevent simultaneous deployments to the same service \+ infrastructure combination. This feature is enabled by default.
- **Queue steps**: Use Queue steps when you want to control the sequence of multiple pipeline executions. You can use Queue steps on different pipelines or on multiple executions of the same pipeline.
* * *

## Next stepsDirect link to heading(next-steps)
- [Synchronize parallel stages and step groups using Barriers](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/flow-control/synchronize-deployments-using-barriers.md): Add a Barrier so parallel stages or step groups wait for each other.
- [Pipeline resource constraints](../../../../../continuous-delivery/use-continuous-delivery/manage-deployments/deployment-resource-constraints.md): Review the constraint Harness adds for a service and infrastructure.
- [Control resource usage with Queue steps](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/flow-control/control-resource-usage-with-queue-steps.md): Queue executions that share a resource key.

| [Previous Deployment Flow Control](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/flow-control.md) | [Next Control resource usage with Queue steps](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/flow-control/control-resource-usage-with-queue-steps.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness has several ways to control deployments and resource usage and to protect resources and their capacity limits. Compare the differences, then use the practices below to choose one.