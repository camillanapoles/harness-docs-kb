---
title: "overview"
path: /harness-platform/new-experience/harness-pipelines/overview.md
depth: 3
in_degree: 13
out_degree: 14
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to find pipelines and executions in your project
- How to create a pipeline with the visual editor or Harness AI
- How to set the runtime environment, add steps, and run a pipeline
- How stages work and why a stage is not locked to a type

## Before you beginDirect link to heading(before-you-begin)
- If the pipeline builds code, create a [source code connector](../../../harness-platform/new-experience/harness-platform-resources/connectors.md) for the repository.
- If the pipeline runs on a delegate, install a [delegate](../../../harness-platform/new-experience/harness-platform-resources/delegates/delegate-overview.md) before you run it.

## Navigate to PipelinesDirect link to heading(navigate-to-pipelines)

Pipelines are accessible from anywhere in your project:
1. In your project, go to the left navigation.
2. Expand **Deployments**, and then select **Pipelines**.

The breadcrumb at the top of the page shows your account, organization, and project, followed by **Pipelines**.

## Pipelines listing pageDirect link to heading(pipelines-listing-page)

The Pipelines listing page shows all pipelines and their execution history. It has two tabs: **Pipelines** and **Executions**.

### Pipelines tabDirect link to heading(pipelines-tab)

The Pipelines tab lists every pipeline in the project. The default view shows 7 of 11 columns. The first columns are:

Column

Description

**Name**

The pipeline name. Select it to open the pipeline in Pipeline Studio.

**Store**

Where the pipeline YAML is stored. **Inline** means stored within Harness. Otherwise, it shows the Git provider.

**Version**

The pipeline YAML version.

**Execution status**

The status of the most recent execution, for example, Success, Failed, or Running.

**Recent executions**

A bar chart of the most recent execution results.

The 11 available columns are Name, Store, ID, Description, Tags, Version, Last executed, Execution status, Recent executions, Created, and Updated. Select **Columns** to show or hide columns.

### Filter and sort pipelinesDirect link to heading(filter-and-sort-pipelines)

Use these controls to narrow or reorder the list:
- **Search**: Filter by pipeline name.
- **Add filter**: Filter by Repository, Deployment type, Tags, Name, or Description.
- **Sort**: Last executed \(default\), Last updated, Name \(A to Z\), Name \(Z to A\).
- **Items per page**: Choose 10, 25, or 50 pipelines per page.

Each pipeline row has a **⋮** \(more options\) menu with actions for that pipeline.

### Executions tabDirect link to heading(executions-tab)

The Executions tab lists all pipeline runs across the project, regardless of which pipeline triggered them. The default view shows 8 of 15 available columns. Select **Columns** to customize what is displayed.

**ID**

Unique identifier for the execution.

**Pipeline name**

The name of the pipeline that ran.

**Tags**

Tags applied to the execution.

The pipeline version.

**Repository**

Source code repository associated with the run.

**Commit**

The commit SHA that triggered the run.

**Committer**

Who made the triggering commit.

**Build artifacts**

Artifacts produced by the run.

**Deployment**

Services and environments targeted by the run.

**Input sets**

Input sets used at runtime.

**Notes**

Custom notes added to the execution.

**Trigger**

What triggered the run: manual, webhook, schedule, or artifact.

**Start time**

When the execution started.

**Duration**

How long the execution took.

**Pipeline timeout**

The timeout configured for the pipeline.

### Filter executionsDirect link to heading(filter-executions)

Use these controls to narrow down the list:
- **Status**: Select **Status** to filter by execution state. Available states: Success, Failed, Aborted, Running, Queued, Paused, Expired, Waiting, Approval Waiting, Intervention Waiting.
- **My executions**: Select **My executions** to show only runs triggered by your user account.
- **Add filter**: Select **\+ Add filter** to filter by **Generic fields** \(Timeframe, Pipeline, Pipeline Tags, Execution Notes, Execution ID, Trigger Type, Trigger Identifier, Input Sets, Repository\), **Deployment fields** \(Deployment Type, Services, Environments, Artifacts, Build Repository, Branch\), or **Build fields** \(Build Repository, Build Type, Build Tag, Source Branch, Target Branch, PR Number, Commit Branch\).

### Sort executionsDirect link to heading(sort-executions)

Select the sort dropdown to order by: Name \(A to Z\), Name \(Z to A\), Status \(A to Z\), Status \(Z to A\), Start time \(newest first\), Start time \(oldest first\), Pipeline timeout \(newest first\), Pipeline timeout \(oldest first\).
* * *

## Create a pipelineDirect link to heading(create-a-pipeline)

There are two ways to create a pipeline: the visual editor and Harness AI.

### Visual editorDirect link to heading(visual-editor)

1

**Create the pipeline**

On the Pipelines listing page, select **\+ Create pipeline** in the top-right corner. The **Create pipeline** panel opens.
1. In **Name**, enter a name for the pipeline. Harness suggests an **Id** from the name. Select the pencil icon next to the **Id** to edit it.
2. Optional: In **Template**, select **Select Pipeline Template** to start from a pipeline template.
3. In **Storage**, choose where to store the pipeline YAML. The default is **Inline**, which stores the pipeline in Harness. To store it in a Git repository, choose **Harness Code**, **GitHub**, **GitLab**, **Bitbucket**, **Azure Repos**, or **Git**.
4. Optional: Expand **Metadata** to add a **Description** and **Tags**.
5. Select **Start**.

Harness opens the pipeline in **Pipeline Studio**. The canvas is empty: a new pipeline has no stage or step by default.

2

**Add a stage**

On the canvas, select the **\+** button to open the **Add stage** panel, and then choose a stage type. Follow the flow for that type. **Build** asks you to select a language or runtime and adds the matching steps. **Deploy** walks you through the deployment target, services, environments, strategy, and runtime.

Go to to review each stage type and configuration section.

3

**Set the runtime environment**

For a **Deploy** stage, choose where the stage runs in the **Runtime** step of the **Add stage** flow. For any stage, open the **Edit stage** panel and select **Runtime Environment** to set the **Platform**, the **Runtime**, and any **Shared paths**.

Go to to review these settings, and go to [Infrastructure and runtimes](../../../harness-platform/new-experience/harness-pipelines/overview/overview/infrastructure.md) for the YAML configuration of each runtime type.

4

**Add steps**

Add the steps that the stage runs. In the stage card on the canvas, select **Add \+** to open the **Add step** panel. Select a category or enter a name in **Find steps**, and then select a step. A **Build** stage already contains the steps for the language you selected. Steps run in the order they are defined. You can group steps, run them in parallel, or loop over them with a strategy.

Go to [Steps](../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) to review the available step types and their advanced settings.

5

**Configure pipeline settings**

Select the **⚙** \(gear\) icon in the top-right corner of the canvas to open the **Configure pipeline** panel. Set inputs, delegate, notifications, clone behavior, and timeout duration as needed, and then select **Submit**.

Go to [Pipeline settings](../../../harness-platform/new-experience/harness-pipelines/overview/pipeline-settings.md) to review each setting.

6

**Run the pipeline**

In Pipeline Studio, select **Save changes** to save the pipeline, and then select **Run**. If the pipeline has inputs, enter the values in the **Run Pipeline** dialog, or select **\+ Add** under **Input Sets** to apply a saved [input set](../../../harness-platform/new-experience/harness-pipelines/overview/input-sets.md). Select **Run pipeline**.

Go to the **Executions** tab and select the run to open the execution detail view. Go to [Execution logs](../../../harness-platform/new-experience/harness-pipelines/overview/overview-2.md) to read stage and step logs.

You can build the same pipeline in the **YAML** editor instead of the canvas. Go to [Pipeline Studio](../../../harness-platform/new-experience/harness-pipelines/overview/pipeline-studio.md) to switch between the two editors.

### Harness AIDirect link to heading(harness-ai)

You can describe a pipeline in natural language and let Harness AI create it for you. Select the Harness AI chat panel from the left side of any page in Harness to get started.

**Describe the pipeline you want**

Type a description of the pipeline. For example:

> create a pipeline with a run step in it, that prints hello world

Harness AI processes your request and generates a pipeline definition.

**Review and accept**

The assistant shows the proposed pipeline YAML and asks you to confirm creation.

Review the YAML, then select **Accept** to create the pipeline or **Deny** to cancel.

**Open in Harness, review and run pipeline**

After accepting, Harness AI confirms the pipeline is created and shows an **Open in Harness** button. Select it to open the pipeline in Pipeline Studio, where you can review, adjust, and run it.

AI-created pipelines appear immediately in the Pipelines listing page.
* * *

## StagesDirect link to heading(stages)

Harness does not lock a stage to a type. A stage is a container for steps, and you can combine any mix of steps in a single stage: build, deploy, test, or approve. When you add a stage, types such as **Build** or **Deploy** appear as starting points that pre-populate relevant configuration, but they do not restrict what you configure afterward.

**Example**

Select the **Build** template to configure CI steps and infrastructure. Then, in the same stage, add a service, an environment, and deployment steps right after your build steps. Build and deploy run together in a single stage.
* * *

## Next stepsDirect link to heading(next-steps)
<details>
<summary>Menu</summary>

- Go to [Pipeline Studio](../../../harness-platform/new-experience/harness-pipelines/overview/pipeline-studio.md) to build and edit pipelines using the Visual and YAML editors.
- Go to [Pipeline settings](../../../harness-platform/new-experience/harness-pipelines/overview/pipeline-settings.md) to configure delegates, inputs, notifications, clone behavior, timeout, and execution controls.
- Go to [Stages](../../../harness-platform/new-experience/harness-pipelines/overview/overview.md) to understand the stage model and available stage types.
- Go to [Steps](../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) to review the step types available inside a stage.
- Go to [Execution controls](../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls.md) to configure looping, concurrency, failure handling, conditions, and timeout.
- Go to [Input sets](../../../harness-platform/new-experience/harness-pipelines/overview/input-sets.md) to save and reuse runtime input values across runs.
- Go to [Execution logs](../../../harness-platform/new-experience/harness-pipelines/overview/overview-2.md) to inspect logs and artifacts from a pipeline run.
- Go to [Pipeline YAML reference](../../../harness-platform/new-experience/harness-pipelines/overview/yaml-reference.md) to find every supported pipeline YAML key, event triggers, and concurrency.
- Go to [Stage YAML reference](../../../harness-platform/new-experience/harness-pipelines/overview/overview/stages.md) and [Step YAML reference](../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps.md) to review the stage and step keys in depth.
- Go to [Expression mapping](../../../harness-platform/new-experience/harness-pipelines/overview/expressions.md) to map expressions from the earlier pipeline syntax to v1.

</details>


| [Previous Troubleshooting](../../../harness-platform/new-experience/harness-cli/cli/troubleshooting.md) | [Next Pipeline Studio](../../../harness-platform/new-experience/harness-pipelines/overview/pipeline-studio.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A pipeline is the top-level execution unit in Harness. It contains one or more stages, and each stage groups steps that perform work: building an artifact, deploying a service, running tests, or waiting for approval. Pipelines can be triggered manually, by a webhook, on a schedule, or on a new artifact.