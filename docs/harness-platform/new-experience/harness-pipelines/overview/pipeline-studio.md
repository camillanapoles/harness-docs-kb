---
title: "pipeline-studio"
path: /harness-platform/new-experience/harness-pipelines/overview/pipeline-studio.md
depth: 4
in_degree: 3
out_degree: 7
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to use the Visual editor to build and navigate pipeline stages on the canvas
- How to use the YAML editor and the inline Edit overlays for individual steps and stages
- How to use the Configure pipeline panel to set per-pipeline inputs, delegate, notifications, and other settings
- Where to find execution history, triggers, and input sets for a pipeline
* * *

## StudioDirect link to heading(studio)

The Studio tab contains the pipeline canvas. The canvas includes:
- **Visual / YAML toggle**: centered at the top of the canvas. Switches between the two editor modes.
- **Gear icon \(⚙\)**: top-right corner of the canvas. Opens the panel for inputs, delegate, notifications, clone, timeout, and rerun behavior.
- **Save changes**: saves your edits to the pipeline. The button appears when the pipeline has unsaved changes. Select the arrow next to it to open a dropdown with **Compare change diff**.
- **Run**: triggers a manual pipeline execution from the current definition.
- **Error indicator**: the counters at the bottom-left of the canvas show the number of errors, warnings, and information messages for the pipeline.

### Visual editorDirect link to heading(visual-editor)

The Visual editor displays a graphical canvas of your pipeline stages. Use it to build and navigate the pipeline structure without writing YAML.

### Add a stageDirect link to heading(add-a-stage)
1. Select the **\+** button on the canvas.
2. The **Add stage** panel opens on the right. Choose the type of stage you want to create:

Type

Description

**Build**

Compile, test, and validate your code.

**Deploy**

Deploy one or more services and environments.

**Infrastructure**

Provision and manage cloud infrastructure.

**Blank canvas**

Start with an empty stage and add steps manually.

**Template**

Apply a stage template from the template library.

**Chained pipeline**

Chain multiple pipelines together.

**Serial group**

Add a group of stages.

**Parallel group**

Add stages that run simultaneously.
1. Select a type, and then follow the flow for that type.

Selecting **Build** asks for a language or runtime and adds the matching steps. Selecting **Deploy** walks you through the deployment target, services, environments, strategy, and runtime. Go to [Build](../../../../harness-platform/new-experience/harness-pipelines/overview/overview/build.md) and [Deploy](../../../../harness-platform/new-experience/harness-pipelines/overview/overview/deploy.md) for each flow. You can add, remove, or modify any of the resulting configuration. The type is a starting point, not a restriction.

### Add a stepDirect link to heading(add-a-step)
1. In the stage card on the canvas, select **Add \+**.
2. The **Add step** panel opens on the right. Select a category, or enter a name in **Find steps**.
3. Select a step to configure it.

Go to to review the categories and step types.

### Stage actionsDirect link to heading(stage-actions)

Select the **⋯** \(more options\) icon on a stage to open the stage menu:

Action

**Edit**

Open the stage configuration.

**Save as template**

Save the stage as a reusable stage template.

**Add stage before**

Insert a new stage before this stage.

**Add stage after**

Insert a new stage after this stage.

**Delete**

Remove the stage from the pipeline.

### Canvas controlsDirect link to heading(canvas-controls)

The bottom-left corner of the canvas has navigation controls: **Map**, zoom out \(**–**\), zoom in \(**\+**\), a percentage readout, **Reset**, and a fullscreen button. Use these to navigate larger pipelines.

### YAML editorDirect link to heading(yaml-editor)

The YAML editor gives you direct access to the pipeline's YAML definition. All changes you make here are reflected immediately in the Visual editor when you switch back. The top-right corner of the YAML editor has the **⚙** \(gear\) icon for the **Configure pipeline** panel, a copy button, and a download button.

The pipeline YAML uses `pipeline:` as the root key. Each pipeline, stage, and step has an `id` \(used in expressions\) and a `name` \(the display label\). Stages define their `runtime` and `platform`; steps define their work under `run`.

The YAML editor validates your pipeline as you type and highlights schema errors inline. Errors are also reflected in the error count indicator at the bottom of the canvas. You can save a pipeline with warnings, but you must resolve execution-blocking errors before you run it.

### Edit steps and stages from the YAML viewDirect link to heading(edit-steps-and-stages-from-the-yaml-view)

While in the YAML editor, Harness overlays inline **Edit** and **Edit stage** links directly on the YAML. These appear when you hover over a step or stage block. Selecting one opens the UI form panel on the right side of the screen, the same panel you would see in the Visual editor, without leaving the YAML view.
- **Edit** \(on a step\): opens the step form with Name, Id, script or configuration fields, and an **Advanced** section for timeout, on failure, strategy, conditional execution, and policy enforcement. Select **Update step** to apply.
- **Edit stage** \(on a stage\): opens the **Edit stage** panel. Select a section on the left: **Stage details**, **Code & build**, **Deploy**, **Infrastructure**, **Inputs & outputs**, **Execution controls**, or **Runtime Environment**. Select **Update stage** to apply.

You can also use the inline **Add step** link that appears under a stage or step group to insert a new step directly from the YAML view.

This lets you stay in YAML while still using the form UI for individual components, which is useful when you want to hand-edit most of the YAML but prefer the form for a specific step's configuration.

### Switch between editorsDirect link to heading(switch-between-editors)

Select **Visual** or **YAML** in the toggle at the top of the canvas to switch modes. Harness converts your current state to the other format automatically.

**Fix errors before switching to Visual**

If the YAML contains errors, the **Visual** toggle shows a red error indicator and switching is blocked. Fix all errors in the **Problems** panel at the bottom of the editor before switching back to the Visual editor.

### Configure pipelineDirect link to heading(configure-pipeline)

Select the **⚙** \(gear\) icon in the top-right of the canvas to open the **Configure pipeline** panel. This panel contains per-pipeline settings:

Setting

**Inputs**

Define typed runtime parameters for the pipeline.

**Delegate**

Select delegate tags to route execution to a specific delegate.

**Notifications**

Set up alerts for pipeline events \(start, success, failure, paused\).

**Clone**

Control how the pipeline clones the source repository.

**Timeout duration**

Maximum time the pipeline is allowed to run before being terminated.

**Allow Selective stage execution**

When enabled, you can choose which stages to run instead of the full pipeline.

**Is input data uneditable when rerunning?**

When enabled, pipeline inputs stay fixed and cannot be edited when you rerun an execution.

Select **Submit** to apply your changes. Go to [Pipeline settings](../../../../harness-platform/new-experience/harness-pipelines/overview/pipeline-settings.md) to review each setting in detail.
* * *

## ExecutionsDirect link to heading(executions)

The Executions tab lists all runs for this pipeline, scoped to this pipeline only. The default view shows 7 of 13 columns: ID, Repository, Commit, Build artifacts, Deployment, Start time, and Duration. Select **Columns** to show or hide columns.

Use **Search by Pipeline name**, **Status**, **My executions**, and **\+ Add filter** to narrow the list. Use the sort dropdown to order by start time. The default order is newest first.

Select any execution to open the execution detail view, where you can inspect logs, stage results, inputs used, and artifacts produced. Each row also has a **⋮** \(more options\) menu:

**View details**

Open the execution detail view.

**View pipeline**

Open the pipeline in Pipeline Studio.

**Re-run**

Start a new execution of the pipeline.

**Abort**

Stop a running execution.

**View compiled YAML**

View the YAML that Harness executed.

**Compare compiled YAML**

**Add notes**

Add a note to the execution.

**Download log**

Download the execution log.

Go to [Execution logs](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-2.md) to learn about the execution detail view.
* * *

## TriggersDirect link to heading(triggers)

The Triggers tab manages what starts this pipeline automatically: webhooks, schedules, new artifacts, or custom events.

Go to [Triggers](../../../../harness-platform/new-experience/harness-platform-resources/triggers.md) to set up and manage triggers for this pipeline.
* * *

## Input setsDirect link to heading(input-sets)

The **Input sets** tab lets you save a collection of runtime input values to reuse across runs. If the pipeline has no runtime inputs defined, this tab shows an empty state.

Go to [Input sets](../../../../harness-platform/new-experience/harness-pipelines/overview/input-sets.md) to create and manage input sets.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Pipeline settings](../../../../harness-platform/new-experience/harness-pipelines/overview/pipeline-settings.md) to review the full reference for the Configure pipeline panel.
- Go to [Pipelines](../../../../harness-platform/new-experience/harness-pipelines/overview.md) to understand the pipeline model and how to create a pipeline.
- Go to [Execution logs](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-2.md) to inspect logs, stage results, and artifacts from a pipeline run.

| [Previous Pipelines](../../../../harness-platform/new-experience/harness-pipelines/overview.md) | [Next Stages](../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md) |

Last updated 5 days ago

Was this helpful?
```bash
pipeline:
 id: hello_world_pipeline
 name: Hello World Pipeline
 description: A simple pipeline that prints Hello World
 tags:
  ai_generated: ""
 stages:
  - id: build
   name: Build
   runtime: cloud
   platform:
    os: linux
    arch: amd64
   steps:
    - id: print_hello
     name: Print Hello World
     run:
      script: echo "Hello World"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Pipeline Studio is the interface for building and editing pipelines. It opens automatically when you create or open a pipeline. A new pipeline opens with an empty canvas that has no stage or step by default. You can author your pipeline visually on the canvas, or write it directly in YAML. Both editors stay in sync and you can switch between them at any point without losing changes.

The pipeline header has four tabs: **Studio**, **Executions**, **Triggers**, and **Input sets**. The header also has **Save changes**, a **⋯** \(more options\) menu, and **Run**.