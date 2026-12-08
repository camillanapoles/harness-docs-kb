---
title: "step-skip-condition-settings"
path: /harness-ai/use-harness-platform/pipelines/step-skip-condition-settings.md
depth: 3
in_degree: 19
out_degree: 10
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to for stages, steps, and step groups.
- How to settings using pipeline status and JEXL conditions.
- How to settings to override stage conditions.
- How to use in conditional execution conditions.
- How Harness conditional executions and failure strategies.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Harness project access**: You need View or Execute permissions on pipelines. Go to [RBAC in Harness](../../../harness-ai/use-harness-platform/platform-access-control.md) to configure these permissions.
- **Pipeline basics**: You should understand pipelines, stages, and steps. Go to [Add a stage](../../../harness-ai/use-harness-platform/pipelines/add-a-stage.md) to learn the basics.
- **JEXL expressions**: Familiarity with JEXL syntax helps you write custom conditions. Go to [Harness expressions and variables](../../../harness-ai/use-harness-platform/variables-and-expressions/harness-variables.md) to learn JEXL syntax.
* * *

## Configure conditional executionsDirect link to heading(configure-conditional-executions)

In Harness, conditional executions are "when" conditions that can be broad, such as "always execute this stage/step", or refined by specific [JEXL](https://commons.apache.org/proper/commons-jexl/) conditions.

You can configure conditional executions for:
- **Stages**: A stage's conditional execution settings apply to all steps in that stage that do not have their own step-level conditional execution settings.
 - If you use [pipeline chaining](../../../harness-ai/use-harness-platform/pipelines/pipeline-chaining.md), you can configure conditional executions for child pipelines.
- **Steps**: A step's conditional execution settings overrides the stage's conditional execution settings.
- **Step groups**: A step group's conditional execution determines when to run that step group. Step group conditional execution settings apply to all steps in the group, and you can apply step-level conditional executions to steps within the group.

For details about how Harness prioritizes stage and step conditional executions, go to .

### Add a stage conditional executionDirect link to heading(add-a-stage-conditional-execution)

The stage conditional execution applies to all steps in the stage that do not have their own conditional execution configured.

To add a stage conditional execution:
1. In your pipeline, select the [stage](../../../harness-ai/use-harness-platform/pipelines/add-a-stage.md) where you want to add the conditional execution.
2. Select the **Advanced** tab.
3. Under **Conditional Execution**, select a broad condition for when you want to execute the stage:
  - **If the pipeline executes successfully up to this point \(default\)**: Run this stage if all previous stages in the pipeline were successful. This is the default and most commonly used setting.
  - **If the previous pipeline or stage fails**: Run this stage only if the prior stage or [chained pipeline](../../../harness-ai/use-harness-platform/pipelines/pipeline-chaining.md) failed.
  - **Always**: Run this stage regardless of the status of prior stages or pipelines.
4. You can add [JEXL](https://commons.apache.org/proper/commons-jexl/) conditions to further refine the conditional execution requirements. To do this, select **And execute this stage only if the following JEXL Condition evaluates to true**, and then enter your JEXL condition.
The stage runs if both the broad condition AND your JEXL condition evaluate to `true`.
Your JEXL condition can include , including the output of previous steps. For example:
  - `<+pipeline.stages.STAGE_ID.spec.execution.steps.STEP_ID.status> == "SUCCEEDED"`
  - `<+environment.name> != "QA"`
  - `<+variable.Boolean1> == "True" && <+variable.Boolean2> == "True"`
5. Save the stage.

YAML example

Here is an example of a stage conditional execution that runs if the stage has executed successfully so far and the build type is PR.

### Add a step conditional executionDirect link to heading(add-a-step-conditional-execution)

A step's conditional execution settings overrides the stage's conditional execution settings.

To add a step conditional execution:
1. In your pipeline, edit the step where you want to add the conditional execution.
2. Select the **Advanced** tab.
3. Under **Conditional Execution**, select a broad condition for when you want to execute the step:
  - **If the stage executes successfully up to this point \(default\)**: Run this step if all previous steps in the stage were successful. This is the default and most commonly used setting.
  - **If the previous step fails**: Run this step only if the prior step failed.
  - **Always**: Run this step regardless of the status of prior steps.
4. You can add [JEXL expressions](http://commons.apache.org/proper/commons-jexl/reference/examples.md) to further refine the conditional execution requirements. To do this, select **And execute this step only if the following JEXL Condition evaluates to true**, and then enter your JEXL condition.
The step runs if both the broad condition AND your JEXL condition evaluate to `true`.
5. Click **Apply Changes**.

YAML example

Here is an example of a step conditional execution that runs if a previous step fails.

You can also configure conditional execution for a **step group**. The condition applies to all steps in the group, while a conditional execution configured on an individual step overrides the step group's condition.

Go to [Organize steps in step groups](../../../harness-ai/use-harness-platform/pipelines/use-step-groups.md) to configure conditions for step groups.

### Remove conditional executionsDirect link to heading(remove-conditional-executions)

Perform the following steps to clear a stage, step, or step group's conditional execution settings:
1. Go to the **Conditional Execution** settings \(on the stage/step **Advanced** tab\).
2. Select **Reset**.
3. In the dialog box, click **Remove** to remove the condition.

### Conditional executions as runtime inputDirect link to heading(conditional-executions-as-runtime-input)

You can also define stage, step group, and step conditional executions settings at runtime by configuring them as [runtime inputs](../../../harness-ai/use-harness-platform/variables-and-expressions/runtime-inputs.md).

To do this, go to the **Conditional Execution** settings where you want to configure a condition to be specified at runtime, change the input type to **Runtime Input**.

When you run the pipeline, you will be prompted to define the conditional execution settings for that run.

Due to the potential complexity of JEXL expressions in conditional executions, [input sets](../../../harness-ai/use-harness-platform/pipelines/input-sets.md) are useful for conditional executions as runtime input. Input sets contain pre-defined runtime inputs that you select at runtime. This eliminates the need to manually enter the entire conditional execution each time.

### Configure conditional execution for steps in the execution and rollback sectionsDirect link to heading(configure-conditional-execution-for-steps-in-the-execution-and-rollback-sections)

When using templates with conditional execution based on custom JEXL expressions, you need to configure the `when` conditions separately for the execution and rollback sections to ensure they run as expected during rollbacks.
- In Step Template: Set the `when` condition as a runtime input:
- Specify the `when` condition to run the step only on successful execution `thus far` in production environments:
- Specify the `when` condition to run the step always in production environments:
* * *

## Variables and expressions in conditional execution settingsDirect link to heading(variables-and-expressions-in-conditional-execution-settings)

Conditional execution settings support [Harness expressions and variables](../../../harness-ai/use-harness-platform/variables-and-expressions/harness-variables.md), including values produced by previous steps.

### Ensure values are available at evaluation timeDirect link to heading(ensure-values-are-available-at-evaluation-time)

The variables and expressions used in a JEXL condition must be resolved before the condition is evaluated.

Because conditional execution determines whether a stage or step runs, the condition cannot depend on a value that is produced only after that stage or step starts.

For example, for a stage-level conditional execution, all variables and expressions referenced in the JEXL condition must be resolved before the stage starts. If the condition references a value produced by a step within the same stage, Harness cannot resolve that value when evaluating the condition. As a result, the condition might not be evaluated as expected or the value might resolve to `null`.

### Compare strings and BooleansDirect link to heading(compare-strings-and-booleans)

When comparing a string with a Boolean, the comparison evaluates to `true` unless the string is literally `false`.

### Reference pipeline, stage, and step statusesDirect link to heading(reference-pipeline-stage-and-step-statuses)

The status values for pipelines, stages, and steps are Java enum values. You can find the available values in the **Status** filter on the pipeline **Execution History** page.

You can reference these status values in JEXL conditions. However, the referenced stage or step must have already executed when the condition is evaluated.
- **Stage status**: To get the status of a stage, use `<+pipeline.stages.STAGE_ID.status>`. For example:
- **Step status**: To get a step's status, use the expression `<+pipeline.stages.STAGE_ID.spec.execution.steps.STEP_ID.status>`, for example:
* * *

## Conditional execution priority and failure handlingDirect link to heading(conditional-execution-priority-and-failure-handling)

Conditional execution settings are evaluated hierarchically. Stage-level conditions are evaluated first, followed by step group and step-level conditions.
1. **Stage**: Stage-level conditional execution determines whether a stage runs. If the condition is met, the stage starts and its step groups and steps are evaluated.
2. **Step group**: Step group-level conditional execution determines whether a step group runs. If the condition is met, the steps in the group are evaluated.
3. **Step**: Step-level conditional execution determines whether an individual step runs. Step conditions are evaluated after the stage and step group conditions. As a result, a step-level condition can prevent an individual step from running even when its stage and step group are running.

In Deploy stages, the **Rollback** phase takes precedence over **Conditional Execution**. As a result, steps configured with **Condition: Always** might not run as expected when a rollback is triggered.

Go to to learn how rollback interacts with conditional execution.

### Understand the effect of a false conditionDirect link to heading(understand-the-effect-of-a-false-condition)

When a JEXL Boolean condition evaluates to `false`, the associated step or stage is skipped.

A skipped step or stage can still appear as successfully completed. This might be the expected behavior when you intentionally want to skip execution. If you need the pipeline to fail instead, configure a [failure strategy for the step or stage](../../../docs/continuous-delivery/x-platform-cd-features/executions/step-failure-strategy-settings.md).

### Failure strategies take precedence over conditional executionDirect link to heading(failure-strategies-take-precedence-over-conditional-execution)

Stages and steps can have both conditional execution and [failure strategies](../../../harness-ai/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md). When you use both, the failure strategy can affect whether a conditional execution is triggered.

For example, assume a pipeline has two stages, `stage1` and `stage2`:
- `stage2` has a **Conditional Execution** setting configured to **Execute this stage only if prior pipeline or stage failed**.
- `stage1` has a **Failure Strategy** configured to **Rollback Stage** for **All Errors**.

If `stage1` encounters an error, the failure strategy rolls back the stage instead of leaving it in a failed state. Because `stage1` is not marked as failed, the conditional execution for `stage2` is not triggered, and `stage2` does not run.

To allow `stage2` to run, configure the failure strategy for `stage1` to **Ignore Failure**. This allows the pipeline to continue while marking `stage1` as failed. The conditional execution for `stage2` can then detect the failure and run `stage2`.

### Run steps when a stage failsDirect link to heading(run-steps-when-a-stage-fails)

If you want specific steps to run when a stage fails, add those steps to the stage's **Rollback** failure strategy settings.

Typically, you do not want a rollback to continue after an error. However, if you need a step to run regardless of whether the rollback succeeds or fails:
1. Add the step to the stage's **Rollback** settings.
2. Set the step's conditional execution to **Always**.
3. Configure the preceding step's failure strategy to **Mark as failure** for **All Errors**.

This configuration ensures that the required step runs even when the preceding step fails.
* * *

## Next stepsDirect link to heading(next-steps)
- [Define a failure strategy on stages and steps](../../../harness-ai/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md): Learn how to configure failure strategies that work together with conditional executions.
- [Harness expressions and variables](../../../harness-ai/use-harness-platform/variables-and-expressions/harness-variables.md): Explore the full reference of Harness expressions you can use in JEXL conditions.
- [Input sets and overlays](../../../harness-ai/use-harness-platform/pipelines/input-sets.md): Create reusable sets of runtime input values for your conditional execution settings.

| [Previous Fail fast pipeline](../../../harness-ai/use-harness-platform/pipelines/failure-handling/fast-fail.md) | [Next Matrices, loops, and parallelism](../../../harness-ai/use-harness-platform/pipelines/looping-strategies.md) |

Last updated 1 month ago

Was this helpful?
```
  when:
   stageStatus: Success
   condition: <+codebase.build.type>=="PR"
```
```bash
- step:
  type: ShellScript
  name: ShellScript_1
  identifier: ShellScript_1
  spec:
   shell: Bash
   executionTarget: {}
   source:
    type: Inline
    spec:
     script: echo hello
   environmentVariables: []
   outputVariables: []
  timeout: 10m
  when:    #indicates the condition
   stageStatus: Failure
```
```
when: <+input>
```
```
when:
 stageStatus: Success
 condition: <+env.type> == "Production"
```
```
when:
 stageStatus: All
 condition: <+env.type> == "Production"
```
```
<+pipeline.stages.somestage.status> == "FAILED"
```
```
<+pipeline.stages.somestage.spec.execution.steps.somestep.status> == "FAILED"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Conditional executions let you control **when a stage or step runs** based on the outcome of your pipeline or other conditions. This allows you to build more dynamic pipelines that respond to different scenarios without requiring manual intervention.

You can use conditional executions independently or together with [failure strategies](../../../harness-ai/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md). For example, you can configure a step to run only when a previous step fails, or check whether a cache was restored and install dependencies only when the cache is not available.