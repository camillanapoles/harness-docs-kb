---
title: "add-note-during-pipeline-execution"
path: /harness-ai/use-harness-platform/pipelines/add-note-during-pipeline-execution.md
depth: 3
in_degree: 4
out_degree: 7
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to to pipeline executions while they run or after they complete.
- How to on existing executions.
- How to to find specific runs.
* * *

## Before you beginDirect link to heading(before-you-begin)

Ensure the following are in place before you begin:
- **Harness account access:** You need access to a Harness account with pipelines. Go to [Getting started with Harness Platform](../../../harness-ai/new-to-harness-platform/get-started.md) to create an account.
- **Pipeline execution permissions:** You need **Execute** permission on to add or edit notes on pipeline executions. To get this permission, an administrator must assign you a role that includes it. Go to [RBAC in Harness](../../../harness-ai/use-harness-platform/platform-access-control.md) to understand role-based access control and [Manage roles](../../../harness-ai/use-harness-platform/platform-access-control/add-manage-roles.md) to configure role assignments.
* * *

## Add a note to a pipeline executionDirect link to heading(add-a-note-to-a-pipeline-execution)

You can add a note to a pipeline execution while it is running and even after the execution is completed.

To add notes for a pipeline after it has completed execution, navigate to the Execution List \(history\) and click the three-dot menu next to the execution for which you want to add notes, and then select **Add Execution Notes**.

Alternatively, select an execution and click **Add a Note** in Pipeline Studio.
* * *

## Edit the note to a pipeline executionDirect link to heading(edit-the-note-to-a-pipeline-execution)

You can update an existing note on a pipeline execution while it is running or after it has completed.

Perform the following steps to edit a note:
1. Go to Execution History and open the execution you want to update.
2. In Pipeline Studio, click **View Note**.
3. Update the note as needed and save your changes.
* * *

## Filter executions by notesDirect link to heading(filter-executions-by-notes)

You can create filters based on text present in execution notes and search across executions using these filters.

This feature requires the `CDS_EXECUTION_LIST_FILTERS` feature flag. Contact [Harness Support](mailto:support@harness.io) to enable it.

In the example, notes were added indicating whether the executed pipeline contained a single stage or multiple stages. This demonstrates how you can use execution notes. You can use any criteria such as ticket number, change request number, deployment details, or pipeline changes to filter execution notes.

The following example shows filtering based on execution notes across multiple runs of a pipeline, where some executions include a single stage while others include two or three stages.
- Using the keyword `single`
- Using the keyword `two`
- Using combination of keywords `single` , `two` and `three`
* * *

## Next stepsDirect link to heading(next-steps)
- [View and compare pipeline executions](../../../harness-ai/use-harness-platform/pipelines/executions-and-logs/view-and-compare-pipeline-executions.md): View compiled YAML and compare execution differences.
- [Executions management](../../../harness-ai/use-harness-platform/pipelines/executions-and-logs/executions-management.md): Manage queued and running executions across your account.
- [Add tags dynamically to execution](../../../harness-ai/use-harness-platform/pipelines/add-tags-dynamically-to-execution.md): Tag pipeline executions for better organization.

| [Previous Dynamic execution pipelines](../../../harness-ai/use-harness-platform/pipelines/dynamic-execution-pipeline.md) | [Next Handle empty strings in input variables](../../../harness-ai/use-harness-platform/pipelines/input-data-preprocessing.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness makes pipeline executions easier to understand and find. Add notes to any execution, such as ticket IDs, change requests, or deployment details, and search for executions using those notes.

This helps you capture the context behind every execution and quickly find the runs you need with the new Execution Notes filter.