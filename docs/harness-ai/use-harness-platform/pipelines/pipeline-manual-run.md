---
title: "pipeline-manual-run"
path: /harness-ai/use-harness-platform/pipelines/pipeline-manual-run.md
depth: 3
in_degree: 5
out_degree: 7
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to for a stage.
- How to when manually executing a stage.
- How to during pipeline execution.
- How to when a manual stage times out or fails.
* * *

## Before you beginDirect link to heading(before-you-begin)

Before you begin, review the following prerequisites.
- **Feature flag enabled**: This feature requires the `PIPE_ENABLE_MANUAL_STAGE_RUN` feature flag. Contact [Harness Support](mailto:support@harness.io) to enable it.
- **Existing pipeline**: You need a pipeline with at least one stage. Go to [Create your first pipeline](../../../harness-ai/use-harness-platform/pipelines/create-pipeline-quickstart.md) to set one up.
- **Pipeline permissions**: You need **Pipeline: Create/Edit** permission to enable manual execution and **Pipeline: Execute** permission to trigger manual stages. Go to [RBAC in Harness](../../../harness-ai/use-harness-platform/platform-access-control.md) to configure pipeline permissions.
* * *

## Enable manual execution of a stageDirect link to heading(enable-manual-execution-of-a-stage)

Perform the following steps to enable manual execution for a stage.
1. In Harness, open your pipeline in Pipeline Studio.
2. Select the stage you want to run manually.
3. In the stage configuration panel, select the **Advanced** tab.
4. Under **Manual Execution**, select the toggle to enable it.
5. In the **Timeout** field, enter the timeout value. The default timeout is 10m. If the stage is not manually triggered within this timeout, the stage fails.
6. Click **Apply Changes**, then click **Save** to save the pipeline.

YAML example
* * *

## Handle runtime inputsDirect link to heading(handle-runtime-inputs)

If your stage includes runtime inputs, you must provide values for those inputs when you manually trigger the stage. You can not run the pipeline until you define values for all required runtime inputs.
* * *

## Run a stage manuallyDirect link to heading(run-a-stage-manually)

When a pipeline reaches a stage marked for manual execution, the pipeline pauses and waits for you to manually trigger the stage.

Perform the following steps to manually trigger a stage during pipeline execution.
1. Navigate to the pipeline execution view. The stage marked for manual execution shows a **Waiting** status. A **Run** button appears next to the stage name.
The **Run** button is visible only after you define values for all runtime inputs required by the stage.
2. Click **Run**.
3. If the stage requires runtime inputs, the **Run Stage** dialog opens. Enter the required values, then click **Run Stage**.
4. The stage begins executing.

The pipeline does not proceed to the next stage in sequential order until the manual stage completes successfully.
* * *

## Execution behaviorDirect link to heading(execution-behavior)

Manual execution affects the stage that is configured for manual execution.
- The pipeline waits while the stage is in the **Waiting** state.
- Sequential stages after the manual stage do not start until the manual stage is triggered and successfully completes.
- Stages that run in parallel with the manual stage are independent and continue to execute without waiting for the manual stage.
* * *

## Failure of a manual stageDirect link to heading(failure-of-a-manual-stage)

A manual stage can fail in two ways:
1. **Timeout failure**: The stage is not manually triggered within the defined timeout period.
2. **Execution failure**: The stage is triggered but fails during execution \(for example, a step inside the stage fails\).

### Timeout failureDirect link to heading(timeout-failure)

If the manual stage times out because it was not manually triggered within the defined timeout:
- The stage status changes to **Failed**.
- The [failure strategy](../../../harness-ai/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md) you configured for the stage takes effect \(for example, mark as success, retry, or run a rollback stage\).
- The pipeline stops if the stage is in a sequential flow, unless the failure strategy continues the pipeline.

### Execution failureDirect link to heading(execution-failure)

If the stage is manually triggered but fails during execution:
- Stage-level failure strategies are overridden by step and step group failure strategies, if present.
- Go to [failure strategies](../../../harness-ai/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md) to configure failure strategies.
* * *

## Next stepsDirect link to heading(next-steps)
- [Conditional execution](../../../harness-ai/use-harness-platform/pipelines/step-skip-condition-settings.md): Run stages only when specific conditions are met.
- [Failure strategies](../../../harness-ai/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md): Define what happens when a stage fails.
- [Runtime inputs](../../../harness-ai/use-harness-platform/variables-and-expressions/runtime-inputs.md): Provide values at execution time instead of defining them in the pipeline.
* * *

| [Previous Input sets](../../../harness-ai/use-harness-platform/pipelines/input-sets.md) | [Next Failure handling](../../../harness-ai/use-harness-platform/pipelines/failure-handling.md) |

Last updated 1 month ago

Was this helpful?
```bash
stage:
 name: customStage
 identifier: customStage
 description: Initial approval stage
 type: Custom
 spec:
  execution:
   steps:
    - step:
      type: ShellScript #use any step
      name: Setup
      identifier: Setup
      spec:
       shell: Bash
       executionTarget: {}
       source:
        type: Inline
        spec:
         script: echo "Pipeline started - preparing for deployment"
       environmentVariables: []
       outputVariables: []
      timeout: 10m
 tags: {}
 runMode:
  type: Manual #Indicating the stage is set to manual run
  timeout: 10m
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Manual execution allows you to control when a pipeline stage starts. When a stage is configured for manual execution, the pipeline waits for you to manually start the stage before continuing to the next stage in sequential execution.

Manual execution is useful when a stage should not start until an external validation, human decision, or dependent system is ready.