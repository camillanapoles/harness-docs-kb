---
title: "use-step-groups"
path: /harness-ai/use-harness-platform/pipelines/use-step-groups.md
depth: 3
in_degree: 7
out_degree: 8
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to to a pipeline stage
- How to for serial and parallel execution
- How to using expressions
- How to configure including conditional execution, failure strategies, and looping strategies
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Harness project access:** You need View and Edit permissions on . An administrator must assign you a role that includes these permissions. Go to [RBAC in Harness](../../../harness-ai/use-harness-platform/platform-access-control.md) to review how roles and permissions control access to pipelines.
- **Existing pipeline:** You need a pipeline with at least one stage. Go to [Add a stage](../../../harness-ai/use-harness-platform/pipelines/add-a-stage.md) to create a stage if your pipeline does not have one.
* * *

## Add a step groupDirect link to heading(add-a-step-group)

Perform the following steps to add a step group:
1. Go to the pipeline stage where you want to add a step group.
2. In the stage's **Execution** tab, click **Add Step**, and then select **Add Step Group**.
3. Enter a name for the step group.
4. When you manually add a step group, you can enable containerized step groups by selecting the **Enable container based execution** option. Go to [Containerize step groups](../../../docs/continuous-delivery/x-platform-cd-features/cd-steps/containerized-steps/containerized-step-groups/index.md) to configure container-based execution for step groups.
5. Select **Apply Changes**.
6. Add or drag steps into the step group, and then configure the steps as usual.

YAML example: Step group in a Build stage

The following YAML example includes one stage with three steps. Two steps are in a step group, and one step is not in the step group.
* * *

## Organize steps and step groupsDirect link to heading(organize-steps-and-step-groups)

You can have multiple step groups in the same stage. Step groups can run in parallel.

Within each step group, you can arrange the steps to run sequentially, in parallel, or a combination.

Running groups or steps in parallel can have significant impacts on resource allocation.

### Resource consumption with parallel executionDirect link to heading(resource-consumption-with-parallel-execution)

When you use self-managed build infrastructures, running steps or step groups in parallel can improve execution time by running multiple sets of tasks at the same time. However, this can also increase the resource consumption of the infrastructure during pipeline execution.

When you use Harness-managed build infrastructures, Harness bills your account based on the compute resources used during each pipeline execution. Running steps or step groups in parallel increases your resource consumption, and your account is billed accordingly. Go to to review how parallel execution affects billing.

### Step group nestingDirect link to heading(step-group-nesting)

You cannot create a step group inside another step group, but you can configure the steps within a group to run in parallel. You can also run multiple step groups in parallel.
* * *

## Reference step group dataDirect link to heading(reference-step-group-data)

To reference a step, step setting, variable, output, or other data from a step in a step group, you must include the step group ID in the [expression](../../../harness-ai/use-harness-platform/variables-and-expressions/harness-variables.md), such as:

For example, the following reference calls an output variable named `outVar1` that comes from a step with the ID `run_script` that is inside a step group with the ID `StepGroup1`:

### Referencing outputs from parallel stepsDirect link to heading(referencing-outputs-from-parallel-steps)

Steps running in parallel cannot reference output data from each other, since the data might not be available if a step in the group is still running. A step can reference outputs only from other steps that have already finished running.
* * *

## Step group advanced configurationDirect link to heading(step-group-advanced-configuration)

You can configure **Conditional Execution**, **Failure Strategy**, and **Looping Strategy** settings for step groups. These settings apply to all steps in the group, unless an individual step has its own settings.

However, if a step within the group has its own step-level **Conditional Execution** or **Failure Strategy**, then the individual step's settings override the step group's settings for that single step.

If you configure stage-level **Conditional Execution** and **Failure Strategy** settings, then those settings apply to any step groups or steps that do not have their own **Conditional Execution** and **Failure Strategy** settings.

Perform the following steps to access Conditional Execution, Failure Strategy, and Looping Strategy settings for step groups:
1. Select the step group name in the Pipeline Studio.
2. Select **Advanced** on the **Step Group** settings panel.
3. Configure the required settings.
* * *

## Next stepsDirect link to heading(next-steps)
- [Step skip condition settings](../../../harness-ai/use-harness-platform/pipelines/step-skip-condition-settings.md): Configure when steps or step groups should skip execution.
- [Define failure strategies](../../../harness-ai/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md): Configure how steps and step groups handle failures.
- [Looping strategies](../../../harness-ai/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md): Apply matrix, repeat, or parallelism strategies to step groups.

| [Previous Rerun pipeline with original definition and inputs](../../../harness-ai/use-harness-platform/pipelines/re-run-with-original-definition-and-inputs.md) | [Next Configure high/low priority partitions](../../../harness-ai/use-harness-platform/pipelines/configure-high-low-priority-partitions.md) |

Last updated 1 month ago

Was this helpful?
```
- stage:
  type: CI
  name: build
  identifier: build
  spec:
   cloneCodebase: false
   infrastructure:
    ...
   execution:
    steps: # Step container for the entire stage.
     - stepGroup: # Step group flag.
       name: sg1 # Step group name.
       identifier: sg1 # Step group ID.
       steps: # Step container for the step group. The following two steps are in the step group.
        - step:
          type: Run
          name: Run_1
          identifier: Run_1
          spec:
           ...
        - step:
          type: Run
          name: Run_2
          identifier: Run_2
          spec:
           ...
     - step: # This step is outdented so that it is not in the step group.
       type: Run
       name: Run_3
       identifier: Run_3
       spec:
        ...
```
```
<+execution.steps.STEP_GROUP_ID.steps.STEP_ID.SETTING_NAME>
```
```
<+execution.steps.StepGroup1.steps.run_script.output.outputVariables.outVar1>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Step groups organize related steps within a pipeline and can run their steps sequentially or in parallel, providing fine-grained control over execution flow and resource utilization.

Step groups can have conditional execution, failure strategies, and looping strategies that apply to all steps in the group.

Step groups help you to:
- Improve test times in pipelines that include a lot of tests.
- [Run health checks on background services](../../../docs/continuous-integration/use-ci/manage-dependencies/health-check-services.md).
- Organize complex stages that have lots of steps.