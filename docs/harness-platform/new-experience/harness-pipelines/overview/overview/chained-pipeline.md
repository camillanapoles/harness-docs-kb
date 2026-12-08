---
title: "chained-pipeline"
path: /harness-platform/new-experience/harness-pipelines/overview/overview/chained-pipeline.md
depth: 5
in_degree: 2
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- What a chained pipeline stage is and when to use one
- How to create a chained stage and pass inputs to a child pipeline
- How to read outputs from a child pipeline back into the parent pipeline
- How Harness resolves remote Git-stored child pipelines
- How looping strategies apply to chained stages

## When to use chained pipeline stagesDirect link to heading(when-to-use-chained-pipeline-stages)
- You have a reusable pipeline \(for example, a standard test suite or a compliance scan\) that multiple parent pipelines need to call
- Your deployment process is too complex for a single pipeline and you want to break it into composable sub-pipelines
- You want to enforce a common pipeline as a required gate; chaining it ensures it always runs in its entirety
- You need to pass data from a parent pipeline into a child pipeline, or read outputs from the child back in the parent

## LimitationsDirect link to heading(limitations)
- **Nested chaining is not supported.** A child pipeline cannot itself contain chained pipeline stages.
- Artifacts, test results, and logs from the child pipeline live in the child pipeline's execution history, not the parent's.
- Pre-flight checks skip child pipeline validation during manual runs of the parent.
- Auto-suggested expressions are supported in the **Inputs** tab of the chained stage, but not in the **Outputs** tab.
- Runtime input changes in child pipelines require opening the **Inputs** section in the parent to pick up the updates.

## Create a chained pipeline stageDirect link to heading(create-a-chained-pipeline-stage)

**To add a Chained pipeline stage:**
1. On the pipeline canvas, select **\+** to add a stage.
2. In the **Add stage** panel, select **Chained pipeline**.
3. Select the pipeline you want to chain from the pipeline selector. You can select pipelines from any org or project in your account that you have read access to.
4. Configure any inputs the child pipeline requires.
5. Select **Add stage**.

You can add multiple chained pipeline stages in the same parent pipeline, including chaining the same child pipeline more than once with different inputs.

## YAMLDirect link to heading(yaml)

In YAML, a chained pipeline stage uses the `chain` key. The `uses` field references the child pipeline using the full `org/project/pipeline_id` path:

## Pass inputs to a child pipelineDirect link to heading(pass-inputs-to-a-child-pipeline)

If the child pipeline defines inputs, you pass values for them under `chain.with.inputs` in the parent. The input names must match exactly what the child pipeline defines.

**Child pipeline**: defines an `env` input:

**Parent pipeline**: passes a value for `env`:

You can also pass a pipeline-level expression instead of a fixed value:

## Read outputs from a child pipelineDirect link to heading(read-outputs-from-a-child-pipeline)

To read a value produced by the child pipeline back in the parent, map it using `chain.with.outputs`. Each output entry has a `name` \(what you call it in the parent\) and a `value` \(an expression referencing the child pipeline's output\):

Reference the mapped output in a subsequent parent stage:

The child pipeline must fully complete before its outputs are available to downstream stages in the parent.

Go to [Output variables with chained pipelines](../../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/chained-pipeline-output-variables.md) to review the full reference.

## Re-run chained pipelinesDirect link to heading(re-run-chained-pipelines)

When you re-run a parent pipeline that has a failed chained stage, Harness re-executes only the failed stage inside the child pipeline, not the entire child pipeline from the start. This preserves successful work and reduces re-run time.

## Remote chained pipelinesDirect link to heading(remote-chained-pipelines)

When the parent and child pipelines are stored in remote Git repositories, Harness resolves the child using these rules:

Parent

Child

Branch used for child

Inline

Remote

Child's default branch

Parent's branch; child resolved inline

Remote \(same repo\)

Same branch as parent

Remote \(different repo\)

## Loop strategiesDirect link to heading(loop-strategies)

You can apply a **matrix**, **for loop**, or **while loop** looping strategy to a chained pipeline stage to run the same child pipeline multiple times with different inputs. Go to [Strategy](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md) to configure each looping option.

Example: deploy to multiple environments using a matrix:

## ConsiderationsDirect link to heading(considerations)
- Each pipeline \(parent and child\) uses its own delegate, settings, and governance rules during execution
- Notification settings from the parent apply to the parent execution; the child uses its own notification settings
- Approval steps in the child pipeline pause the child; the parent waits until the child resumes and finishes
- Execution controls \(failure strategy, conditional execution, timeout\) on the chained stage apply to the child pipeline as a unit, not to individual stages inside it

## Next stepsDirect link to heading(next-steps)
- Go to [Stage overview](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md) to understand how stages work and how to add them to a pipeline.
- Go to [Output variables with chained pipelines](../../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/chained-pipeline-output-variables.md) to review the full output variables reference.
- Go to [Strategy](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md) to apply looping strategies to a chained stage.

| [Previous Template](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/template.md) | [Next Serial group](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/serial-group.md) |

Last updated 5 days ago

Was this helpful?
```
pipeline:
 id: parent_pipeline
 name: Parent Pipeline
 stages:
  - name: deploy-to-staging
   id: deploy_to_staging
   chain:
    uses: my-org/my-project/child_pipeline
    with:
     inputs:
      env: staging

  - name: deploy-to-production
   id: deploy_to_production
   chain:
    uses: my-org/my-project/child_pipeline
    with:
     inputs:
      env: production
 clone:
  enabled: false
```
```typescript
pipeline:
 id: child_pipeline
 name: Child Pipeline
 inputs:
  env:
   type: string
   default: dev
   desc: Target environment
 stages:
  - name: run
   id: run
   steps:
    - name: print-env
     id: print_env
     run:
      script: echo "Deploying to ${{ inputs.env }}"
 clone:
  enabled: false
```
```
pipeline:
 id: parent_pipeline
 name: Parent Pipeline
 stages:
  - name: chain-stage
   id: chain_stage
   chain:
    uses: my-org/my-project/child_pipeline
    with:
     inputs:
      env: production
 clone:
  enabled: false
```
```
with:
 inputs:
  env: ${{ inputs.target_env }}
```
```
chain:
 uses: my-org/my-project/child_pipeline
 with:
  outputs:
   - name: image_tag
    value: ${{ stages.run.outputs.image_tag }}
```
```
${{ stages.chain_stage.outputs.image_tag }}
```
```
- name: deploy
 id: deploy
 chain:
  uses: my-org/my-project/child_pipeline
  with:
   inputs:
    env: ${{ matrix.env }}
 strategy:
  matrix:
   env:
    - dev
    - staging
    - production
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A **Chained pipeline** stage runs a separate Harness pipeline, the child pipeline, as a single stage inside the current \(parent\) pipeline. The child pipeline executes in full: all its stages, steps, and logic run as if triggered directly. The chained stage passes or fails based on the child pipeline's final status.

You can chain the same child pipeline multiple times in a parent, for example, to deploy to different environments in sequence using the same reusable pipeline.