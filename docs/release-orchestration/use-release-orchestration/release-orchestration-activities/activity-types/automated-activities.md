---
title: "automated-activities"
path: /release-orchestration/use-release-orchestration/release-orchestration-activities/activity-types/automated-activities.md
depth: 4
in_degree: 2
out_degree: 7
images_b64: 0
---
### What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- Understand and how work
- How to using activity inputs
- How to using activity outputs
- How to review an and the for automated activities

### What are automated activities?Direct link to heading(what-are-automated-activities)

An automated activity is an activity that encapsulates a pipeline. It executes as part of a process when its dependencies are met, running the underlying pipeline automatically and handling the execution lifecycle without requiring human input.

### Pipeline activitiesDirect link to heading(pipeline-activities)

Pipeline activities are the primary type of automated activities used in release orchestration. These activities encapsulate pipelines by containing or referencing a Harness pipeline that performs the actual work. When the activity executes, activity variables are mapped to pipeline inputs, allowing you to pass configuration and data from the release orchestration layer down to the pipeline execution.

The system automatically tracks pipeline execution status, providing visibility into what is happening at each step. Pipeline outputs can be captured and used in subsequent activities, enabling you to pass data between them and build complex workflows in which later steps depend on results from earlier ones.

### Activity inputs: passing data to pipelinesDirect link to heading(activity-inputs-passing-data-to-pipelines)

Activity inputs are values that an activity receives from the release process \(from global variables, phase variables, or outputs from previous activities\). These inputs are then mapped to pipeline variables so the pipeline can use them during execution.

**Defining activity inputs**

Configure the `inputs` section in your activity to declare what values the activity expects:

**How activity inputs work**

The data flow for activity inputs follows this pattern:
1. **Process Input defines the value**: When creating a release, you provide values in the process input \(either directly as global variables or mapped from previous activity outputs\)
2. **Activity receives the value**: The activity's `inputs` section receives the value
3. **Value maps to pipeline variable**: The `pipeline.inputSet.variables` section maps the activity input to the pipeline's variable using `<+activityInput.INPUT_NAME>`
4. **Pipeline executes with the value**: The pipeline receives the mapped value and uses it during execution

**Example flow:**

**Pipeline variable requirements**

For an activity input to be mappable to a pipeline, the pipeline must define the variable at the pipeline level with `value: <+input>`:

Without `value: <+input>`, the variable will not appear in the activity's Pipeline Input Mapping interface.

Always define pipeline variables at the pipeline level \(not inside stages\) and set them to `<+input>` to make them available for activity input mapping.
* * *

### Activity outputs: capturing data from pipelinesDirect link to heading(activity-outputs-capturing-data-from-pipelines)

Pipeline activities can capture output variables from pipeline executions. This allows you to extract dynamic values generated during pipeline execution \(such as version numbers, artifact URLs, or configuration IDs\) and use them as inputs to later activities.

**Defining activity outputs**

Configure the `outputs` section in your activity to capture pipeline output variables:

**Output expression syntax**

The expression to capture a pipeline output variable follows this structure:

**Example:**
- Stage ID: `build_stage`
- Step ID: `build_step`
- Output variable name: `VERSION`
- Expression: `<+pipeline.stages.build_stage.spec.execution.steps.build_step.output.outputVariables.VERSION>`

**Pipeline output variable requirements**

For an output variable to be captured, the pipeline step must define it in the `outputVariables` section:

Test your pipeline manually before creating the activity to verify that output variables are generated correctly. Check the step's Output tab in the pipeline execution view.

### Activity outputs in later activitiesDirect link to heading(using-activity-outputs-in-later-activities)

Once an activity captures outputs, those values can be passed to subsequent activities through [process input configuration](../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/variables/variable-mapping.md).

**Example workflow:**
1. Build activity outputs: `ARTIFACT_VERSION = "v1.2.3"`
2. Deploy activity expects input: `VERSION`
3. Process input maps: `VERSION: <+phase.build.activity.build_app.outputs.ARTIFACT_VERSION>`

Go to [Passing Activity Outputs](../../../../release-orchestration/troubleshooting-and-resources/release-orchestration-use-cases/passing-activity-outputs.md) to pass outputs between activities.

### Example \(YAML\)Direct link to heading(example-yaml)

This example shows an activity within a process that references a pipeline. The activity is defined within a phase and references a specific pipeline that executes when the activity runs.

### Best practicesDirect link to heading(best-practices)

**Idempotency**

Design activities to be idempotent so they are safe to retry without causing problems. Idempotent activities produce no side effects when repeated and deliver consistent results regardless of how many times they are executed.

This is especially important in release orchestration, where activities might be retried due to transient failures or manual intervention.

**Error handling**

Implement error handling that provides clear error messages when things go wrong. Use appropriate retry strategies for transient failures, and ensure failure notifications are sent to the right people so issues can be addressed quickly.

Good error handling makes debugging easier and helps releases recover from problems automatically when possible.

**Logging**

Ensure proper logging throughout the activity execution, so you have visibility into what happened. Execution logs should capture the flow of operations, and error details should provide enough context to diagnose issues.

Performance metrics help you understand how long activities take and identify bottlenecks.

**Testing**

Test automated activities thoroughly before using them in production releases. Unit testing verifies individual components work correctly, integration testing ensures activities work well with the rest of the release process, and failure scenario testing helps you understand how activities behave when things go wrong.

### TroubleshootingDirect link to heading(troubleshooting)

If something goes wrong, these pages cover the most likely causes:
- Go to [Troubleshooting Activity Outputs and Input Mapping](../../../../release-orchestration/troubleshooting-and-resources/release-orchestration-troubleshooting/activity-output-troubleshooting.md) to fix outputs that do not reach later activities.
- Go to [Execution Failures](../../../../release-orchestration/troubleshooting-and-resources/release-orchestration-troubleshooting/execution-failures.md) to diagnose an activity or phase that fails.

### Next stepsDirect link to heading(related-topics)

The following topics provide related information.
- [Activities Overview](../../../../release-orchestration/use-release-orchestration/release-orchestration-activities/activities-overview.md)
- [Manual Activities](../../../../release-orchestration/use-release-orchestration/release-orchestration-activities/activity-types/manual-activities.md)
| [Previous Activity Types](../../../../release-orchestration/use-release-orchestration/release-orchestration-activities/activity-types.md) | [Next Manual Activities](../../../../release-orchestration/use-release-orchestration/release-orchestration-activities/activity-types/manual-activities.md) |

Last updated 1 month ago

Was this helpful?
```typescript
activity:
 id: deploy_activity
 name: Deploy Application
 inputs:
  # Declare activity inputs
  RELEASE_VERSION:
   description: "Version to deploy"
   type: string
   default: "v0.0.0"
  TARGET_ENVIRONMENT:
   description: "Environment to deploy to"
   type: string
   default: "staging"
 pipeline:
  pipeline: org/project/deploy_pipeline
  inputSet:
   variables:
    # Map activity inputs to pipeline variables
    - name: releaseVersion
     type: String
     value: <+activityInput.RELEASE_VERSION>
    - name: environment
     type: String
     value: <+activityInput.TARGET_ENVIRONMENT>
```
```
Process Input:
 RELEASE_VERSION: "v1.2.3" (provided by user or from previous activity)
     ↓
Activity Input:
 RELEASE_VERSION: "v1.2.3" (activity receives it)
     ↓
Pipeline Variable Mapping:
 releaseVersion = <+activityInput.RELEASE_VERSION>
     ↓
Pipeline Execution:
 Uses releaseVersion = "v1.2.3"
```
```
pipeline:
 name: Deploy Application
 variables:
  - name: releaseVersion
   type: String
   value: <+input> # Critical: Makes it available for mapping
```
```
activity:
 id: build_activity
 name: Build Application
 outputs:
  # Capture output variable from pipeline
  ARTIFACT_VERSION: <+pipeline.stages.build_stage.spec.execution.steps.build_step.output.outputVariables.VERSION>
  ARTIFACT_URL: <+pipeline.stages.build_stage.spec.execution.steps.publish_step.output.outputVariables.ARTIFACT_URL>
 pipeline:
  pipeline: org/project/build_pipeline
```
```
<+pipeline.stages.<STAGE_ID>.spec.execution.steps.<STEP_ID>.output.outputVariables.<VAR_NAME>>
```
```php
- step:
  type: ShellScript
  name: Build
  spec:
   script: |
    VERSION="v1.2.3"
    export VERSION="$VERSION"
   outputVariables:
    - name: VERSION
     type: String
     value: VERSION
```
```
phase:
 id: deploy_phase
 name: Deploy to Staging1 Phase
 activities:
  - activity: WaitingActivity
   id: WaitingActivity
   name: WaitingActivity
   depends-on: []
   data:
    pipeline:
     pipeline: default/MyProject/MyPipeline
     inputSet: {}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Automated activities execute without human intervention, enabling efficient and consistent release execution. These activities run automatically when their dependencies are satisfied, allowing releases to progress through multiple phases without manual steps.