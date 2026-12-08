---
title: "run-specific-stage-in-pipeline"
path: /harness-ai/use-harness-platform/pipelines/run-specific-stage-in-pipeline.md
depth: 3
in_degree: 8
out_degree: 10
images_b64: 0
---
### What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- Understand .
- How to for a pipeline.
- How to when executing a pipeline.
- How to after a pipeline run completes.
* * *

### Before you beginDirect link to heading(before-you-begin)

Complete the following prerequisites before you run specific stages in a pipeline.
- **Harness project**: You need an existing project. Go to [Organizations and Projects](../../../harness-ai/use-harness-platform/organizations-and-projects.md) to create one.
- **Pipeline with stages**: You need a pipeline with multiple stages. Go to [Add a stage](../../../harness-ai/use-harness-platform/pipelines/add-a-stage.md) to add stages to your pipeline.
- **Pipeline permissions**: You need **Pipeline: Execute** permission to run pipelines. Go to [RBAC in Harness](../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/rbac-in-harness.md) to configure pipeline permissions.
- **Key concepts**: Familiarity with [Harness key concepts](../../../service-reliability-management/new-to-srm/get-started/key-concepts.md) is helpful but not required.
* * *

### Dependent and independent stagesDirect link to heading(dependent-and-independent-stages)

Stage dependencies determine which stages you can select to run when using selective stage execution. Harness distinguishes between dependent and independent stages based on whether a stage requires input or context from another stage.

#### Independent stagesDirect link to heading(independent-stages)

An independent stage is a stage that does not use settings from any other stage. Independent stages can execute without requiring input or context from another stage.

When you select an independent stage to run, you can run it individually without running other stages in the pipeline.

#### Dependent stagesDirect link to heading(dependent-stages)

A dependent stage is a stage that uses another stage's settings. Stages can be dependent on input from previous stages in the following ways:
- **Infrastructure settings**: A stage can inherit infrastructure settings from a previous stage.
- **Services and Environments**: Some settings can be propagated from one stage to another, such as [Services](../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/services/services-overview.md) and [Environments](../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/environments/environment-overview.md).
- **Expressions**: You can use [expressions](../../../harness-ai/use-harness-platform/variables-and-expressions/runtime-inputs.md) to reference stage settings, such as stage variables, step inputs, and step outputs across stages.

To run a dependent stage, you must either:
- Provide the dependencies as runtime inputs when you run the stage.
- Run the dependent stage and all the stages it depends on.

When you select a dependent stage to run, Harness automatically selects all upstream stages that the selected stage depends on. You cannot deselect these upstream stages because they are required for the dependent stage to execute.

This dependency behavior applies to stages that use propagated settings. DAG pipelines use explicit `dependsOn` relationships instead, and selective stage execution does not require you to select every upstream stage. Go to to learn about running DAG pipeline stages manually.
* * *

### Enable selective stage executionsDirect link to heading(enable-selective-stage-executions)

Before you can run specific stages, you must enable selective stage execution in your pipeline settings.

Perform the following steps to enable selective stage execution.
1. In Harness, open your pipeline in Pipeline Studio.
2. In the Pipeline Studio Visual Editor, select **Advanced Options**.
3. In the **Stage Execution Settings** section, select **Yes** for **Allow selective stage\(s\) executions**.

4. Select **Save** to save the pipeline.

YAML example
* * *

### Run specific stagesDirect link to heading(run-specific-stages)

After enabling selective stage execution, you can choose which stages to run when you execute the pipeline.

Consider the following when selecting stages:
- Select stages that have all required inputs and dependencies available.
- A stage that depends on settings from another stage might require the dependent stages to be included in the execution.
- Selective stage execution determines which stages are included in the pipeline execution. It does not change the configuration of the stages.

Perform the following steps to run specific stages in a pipeline.
1. In Harness, navigate to your pipeline and select **Run**.
2. In the **Run Pipeline** dialog, select the **Stages** tab.
3. Select the independent stages you want to run. Harness automatically selects dependent stages and their upstream dependencies.

4. If the selected stages require runtime inputs, provide the required values.

5. Select **Run Pipeline**.

The pipeline executes only the selected stages and their dependencies. Stages that are not selected are skipped. You can view the execution details in the pipeline execution history.
* * *

### Rerun stages from execution historyDirect link to heading(rerun-stages-from-execution-history)

After a pipeline run completes, you can rerun a single stage from the execution history without rerunning the entire pipeline.

Perform the following steps to rerun a stage from execution history.
1. In Harness, navigate to your pipeline and select the **Execution History** tab.
2. Select the execution you want to rerun from.
3. In the execution details view, select **Re-run Stage** on the stage card you want to rerun.

4. If the stage requires runtime inputs, provide the required values in the **Re-run Stage** dialog.
5. Select **Re-run Stage** to start the execution.

You can rerun a stage from execution history even when the pipeline execution was successful. Go to [Execution history and logs](https://app.gitbook.com/s/iHCl4N3pQkjhOYjQoOs7/harness-platform-resources/pipelines/executions-and-logs) to view execution history.
* * *

### Selective stage execution and triggersDirect link to heading(selective-stage-execution-and-triggers)

Selective stage execution can also be used with supported triggers to run specific stages.

For information about configuring a trigger to execute specific stages, go to [Selective pipeline stage execution by using triggers](../../../harness-ai/use-harness-platform/triggers/selective-stage-execution-using-triggers.md).
* * *

### Next stepsDirect link to heading(next-steps)
- [Add a stage](../../../harness-ai/use-harness-platform/pipelines/add-a-stage.md): Learn how to add and configure stages in your pipeline.
- [Runtime inputs](../../../harness-ai/use-harness-platform/variables-and-expressions/runtime-inputs.md): Provide values at execution time instead of defining them in the pipeline.
- [Execution history and logs](https://app.gitbook.com/s/iHCl4N3pQkjhOYjQoOs7/harness-platform-resources/pipelines/executions-and-logs): View and analyze pipeline execution history and logs.

| [Previous Run stages in parallel](../../../harness-ai/use-harness-platform/pipelines/looping-strategies/run-stages-in-parallel.md) | [Next Pipeline chaining](../../../harness-ai/use-harness-platform/pipelines/pipeline-chaining.md) |

Last updated 1 month ago

Was this helpful?
```
pipeline:
 name: My Pipeline
 identifier: My_Pipeline
 allowStageExecutions: true # Enable selective stage execution
 stages:
  - stage:
    name: Build
    identifier: Build
    type: CI
    spec:
     # ... stage configuration ...
  - stage:
    name: Deploy
    identifier: Deploy
    type: Deployment
    spec:
     # ... stage configuration ...
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A pipeline can contain multiple stages that perform different parts of a workflow. Selective stage execution lets you run specific stages instead of running the entire pipeline.

For example, if you need to rerun a stage without running the other stages, you can select that stage when starting a pipeline execution.