---
title: "inputs-and-outputs"
path: /harness-platform/new-experience/harness-pipelines/overview/overview/inputs-and-outputs.md
depth: 5
in_degree: 3
out_degree: 3
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to define typed stage inputs and reference them in steps
- How to export named values from a stage and consume them in downstream stages
- How to inject shared environment variables into every step in a stage
- How to wire inputs, outputs, and environment variables together in a multi-stage pipeline
* * *

## InputsDirect link to heading(inputs)

Stage inputs are typed parameters passed into the stage at runtime. They let you make a stage reusable; the same stage can behave differently depending on the values supplied each time.

### Input fieldsDirect link to heading(input-fields)

**Name**

Identifier for the input. Used to reference it in steps: `${{ inputs.<name> }}`.

**Type**

Data type: `string`, `number`, `boolean`.

**Input label**

Optional display label shown in the run dialog.

**Default value**

Value used if no value is supplied at runtime.

**Required**

When `true`, the pipeline fails at runtime if this input is not provided.

**Validation**

Optional regex or allowed-values constraint on the input.

**Description**

Freeform text describing what the input is for.

### YAMLDirect link to heading(yaml)

Input names support hyphens \(for example, `image-tag`\). Reference them in steps using the same name: `${{ inputs.image-tag }}`.
* * *

## OutputsDirect link to heading(outputs)

Stage outputs export named values that downstream stages can consume. Define an output by giving it a name and setting its value to an expression, typically a reference to a step output variable.

### Output fieldsDirect link to heading(output-fields)

Identifier for the output. Used by downstream stages to reference it: `${{ stages.<stage-id>.outputs.<name> }}`.

**Value**

Expression that resolves to the output value at runtime. Usually a step output expression.

### YAMLDirect link to heading(yaml-1)

The `exports` key is a map of output name to its value expression. Values are evaluated at the end of the stage after all steps complete.

Outputs are only available to stages that run **after** the exporting stage completes. They are not available within the same stage.
* * *

## Environment variablesDirect link to heading(environment-variables)

Environment variables are key-value pairs injected into every step that runs inside the stage. Use them to configure behavior that all steps share, for example, a log level or a target region, without repeating the value in each step's configuration.

### YAMLDirect link to heading(yaml-2)

Environment variable values can be fixed strings or expressions:

Environment variables set at the stage level are available to all steps in the stage. If a step defines its own environment variable with the same name, the step-level value takes precedence.
* * *

## Pass data through a two-stage pipelineDirect link to heading(pass-data-through-a-two-stage-pipeline)

The example below shows a pipeline where `stage-a` accepts runtime inputs \(an image tag and release date\), reads shared configuration from environment variables, and exports a result value. `stage-b` then consumes that exported value from `stage-a` to continue the workflow.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Stage overview](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md) to understand how stages work and how to add them to a pipeline.
- Go to to configure failure strategy, looping, conditional execution, and timeout.
- Go to [Output variables with chained pipelines](../../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/chained-pipeline-output-variables.md) to pass outputs between pipelines.

| [Previous Parallel group](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/parallel-group.md) | [Next Inputs and variables](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/inputs-and-outputs/inputs.md) |

Last updated 5 days ago

Was this helpful?
```typescript
stages:
 - name: stage-a
  id: stage_a
  inputs:
   image-tag:
    type: string
    required: true
   release-date:
    type: string
  steps:
   - name: build
    id: build
    run:
     script: |
      echo "Image tag: ${{ inputs.image-tag }}"
      echo "Release date: ${{ inputs.release-date }}"
```
```bash
stages:
 - name: stage-a
  id: stage_a
  exports:
   build_result: ${{ steps.build.outputs.result }}
  steps:
   - name: build
    id: build
    run:
     script: echo "done"
 - name: stage-b
  id: stage_b
  steps:
   - name: consume
    id: consume
    run:
     script: |
      echo "Result from stage-a: ${{ stages.stage_a.outputs.build_result }}"
```
```php
stages:
 - name: stage-a
  id: stage_a
  env:
   LOG_LEVEL: debug
   REGION: us-east-1
  steps:
   - name: build
    id: build
    run:
     script: |
      echo "Log level: $LOG_LEVEL"
      echo "Region: $REGION"
```
```
env:
 TARGET_ENV: ${{ pipeline.variables.environment }}
 BUILD_NUMBER: ${{ pipeline.sequenceId }}
```
```bash
pipeline:
 id: stage_io_demo
 name: Stage IO Demo
 clone:
  enabled: false
 stages:
  - name: stage-a
   id: stage_a
   inputs:
    image-tag:
     type: string
     required: true
    release-date:
     type: string
   env:
    LOG_LEVEL: debug
    REGION: us-east-1
   exports:
    build_result: ${{ steps.build.outputs.result }}
   steps:
    - name: build
     id: build
     run:
      script: |
       echo "Image tag: ${{ inputs.image-tag }}"
       echo "Release: ${{ inputs.release-date }}"
       echo "Log level: $LOG_LEVEL"
       echo "Region: $REGION"
  - name: stage-b
   id: stage_b
   steps:
    - name: consume
     id: consume
     run:
      script: |
       echo "Stage A result: ${{ stages.stage_a.outputs.build_result }}"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The **Inputs & outputs** section of a stage lets you define three types of data flow:

Field

What it does

**Inputs**

Typed parameters the stage accepts at runtime. Reference them in steps with `${{ inputs.<name> }}`.

**Outputs**

Named values the stage exports after it finishes. Downstream stages reference them with `${{ stages.<stage-id>.outputs.<name> }}`.

**Environment variables**

Key-value pairs injected as environment variables into every step in the stage. Reference them with `$ENV_VAR_NAME`.

To configure these, open a stage on the pipeline canvas and go to the **Inputs & outputs** tab.