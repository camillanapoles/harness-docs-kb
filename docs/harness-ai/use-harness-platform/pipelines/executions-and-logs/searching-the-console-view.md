---
title: "searching-the-console-view"
path: /harness-ai/use-harness-platform/pipelines/executions-and-logs/searching-the-console-view.md
depth: 4
in_degree: 3
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to in the console view.
- How to use to navigate search results efficiently.
- How to for log level and timestamp display preferences.
- How to and resize the steps list in the console view.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Harness account access:** You need access to a Harness account with pipelines. For how to access or create a Harness account, see [Getting started with Harness Platform](../../../../harness-ai/new-to-harness-platform/get-started.md).
- **Pipeline execution permissions:** You need **View** permission on to view execution details and search logs. To get this permission, an administrator must assign you a role that includes it. Go to [RBAC in Harness](../../../../harness-ai/use-harness-platform/platform-access-control.md) to understand role-based access control and [Manage roles](../../../../harness-ai/use-harness-platform/platform-access-control/add-manage-roles.md) to configure role assignments.
- **Completed pipeline execution:** You need at least one completed pipeline execution to search its logs. Go to [Get started with Harness](../../../../docs/continuous-integration/get-started/onboarding-guide.md) to run your first pipeline.
* * *

## Console search keyboard shortcutsDirect link to heading(console-search-keyboard-shortcuts)

Use the following keyboard shortcuts to navigate search results efficiently:

Shortcut

Action

`CMD + F` \(macOS\) or `Ctrl + F` \(Windows/Linux\)

Enable search

`Up` arrow

Move to the previous search result

`Down` arrow or `Enter`

Move to the next search result

`Esc`

Clear and exit search
* * *

## Search step logsDirect link to heading(search-step-logs)

Perform the following steps to search logs for a specific step in your pipeline execution:
1. Navigate to the execution details page.
2. Enable **Console View** if it is not already enabled.
3. Select the step that contains the logs you want to search.
4. In the **Console Logs** panel, select the **Search** icon, or use the find-in-page keyboard shortcut:
  - **macOS:** `CMD + F`
  - **Linux or Windows:** `Ctrl + F`
5. Enter your search query in the search field. Harness immediately highlights all matching results in the console logs.
* * *

## Configure log settingsDirect link to heading(configure-log-settings)

You can configure your preferences for log level filtering and timestamp display.

Perform the following steps to configure log settings:
1. Navigate to the execution details page.
2. Enable **Console View** if it is not already enabled.
3. In the **Console Logs** panel, select the **Settings** icon.
4. Configure your log settings and select **Enable** to apply your settings.

Your log settings preferences are saved for your user session.
* * *

## Collapse and expand step groupsDirect link to heading(collapse-and-expand-step-groups)

In the console view, the steps list shows step groups and parallel steps as sections that you can collapse and expand. This makes it easier to navigate pipelines with large or nested step groups.

Perform the following steps to collapse or expand a step group:
1. Navigate to the execution details page.
2. Enable **Console View** if it is not already enabled.
3. In the steps list, select the chevron to the left of a step group name to collapse or expand it.

All step groups are expanded when the execution opens, and you can keep more than one expanded at the same time.

To make the steps list wider or narrower, drag the divider between the steps list and the log panel.

For stages that run more than once through a looping strategy, such as a matrix, the steps list shows the duration of each run next to its name.
* * *

## Next stepsDirect link to heading(next-steps)
- [View and compare pipeline executions](../../../../harness-ai/use-harness-platform/pipelines/executions-and-logs/view-and-compare-pipeline-executions.md): View compiled YAML and compare execution differences.
- [Download execution logs](../../../../harness-ai/use-harness-platform/pipelines/executions-and-logs/download-logs.md): Download logs from pipeline executions for offline analysis.
- [Troubleshoot pipeline executions](../../../../harness-ai/use-harness-platform/pipelines/troubleshoot-pipeline-executions.md): Resolve issues with console view, log display, and search functionality.

| [Previous View and compare pipeline executions](../../../../harness-ai/use-harness-platform/pipelines/executions-and-logs/view-and-compare-pipeline-executions.md) | [Next Download execution logs](../../../../harness-ai/use-harness-platform/pipelines/executions-and-logs/download-logs.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This feature is in Limited GA and requires enablement. [View all early access features.](../../../../release-notes/features.md)

After running a pipeline in Harness, you can view execution details that include logs and other outputs. The console view provides a built-in search feature to help you quickly find specific log entries, errors, or patterns in your execution logs.