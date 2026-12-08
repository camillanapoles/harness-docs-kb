---
title: "allow-public-access-to-executions"
path: /harness-ai/use-harness-platform/pipelines/executions-and-logs/allow-public-access-to-executions.md
depth: 4
in_degree: 8
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to at the account level.
- How to for public view.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Harness account admin access:** You need account administrator permissions to enable public access at the account level. Go to [RBAC in Harness](../../../../harness-ai/use-harness-platform/platform-access-control.md) to understand role-based access control.
- **Pipeline edit permissions:** You need **Create/Edit** permission on to mark pipelines for public view. To get this permission, an administrator must assign you a role that includes it. Go to [Manage roles](../../../../harness-ai/use-harness-platform/platform-access-control/add-manage-roles.md) to configure role assignments.
- **Feature flag enabled:** Ensure the `PL_ALLOW_TO_SET_PUBLIC_ACCESS` feature flag is enabled for your account.
* * *

## Security considerationsDirect link to heading(security-considerations)

Before enabling public access to pipeline executions, consider the following security implications:
- **Console logs are public:** All console logs for steps in public pipelines are accessible without authentication. Ensure logs do not contain sensitive information such as credentials, API keys, or proprietary data.
- **Execution details are visible:** Pipeline execution details, including input/output variables, stage information, and execution metadata, are visible to anyone with the execution URL.
- **No access control:** Public executions bypass Role-Based Access Control \(RBAC\). Anyone with the execution URL can view the execution details.
- **Cannot be revoked individually:** Once an execution is public, you cannot revoke access to individual execution URLs. You must disable public access for the entire pipeline or account.

Only enable public access for pipelines that do not process or expose sensitive information. Review all console logs and outputs before marking a pipeline for public view.
* * *

## Enable public access to resourcesDirect link to heading(enable-public-access-to-resources)

Perform the following steps to enable public access to resources at the account level:
1. In your Harness account, navigate to **Account Settings**.
2. Select **Authentication**.
3. Enable the **Allow public resources** toggle.
4. In the confirmation dialog, select **Enable**.

Public access is enabled at the account level. You can mark individual pipelines for public view.
* * *

## Enable pipelines for public viewDirect link to heading(enable-pipelines-for-public-view)

After enabling public access at the account level, perform the following steps to mark individual pipelines for public view:
1. In Harness, navigate to your pipeline.
2. Select **Advanced Options**.
3. Enable **Mark this pipeline for public view**.
4. Select **Save**.

All future executions of this pipeline will be publicly accessible. Anyone with the execution URL can view execution details and console logs without signing in to Harness.
* * *

## Next stepsDirect link to heading(next-steps)
- [View and compare pipeline executions](../../../../harness-ai/use-harness-platform/pipelines/executions-and-logs/view-and-compare-pipeline-executions.md): View compiled YAML and compare execution differences.
- [Download execution logs](../../../../harness-ai/use-harness-platform/pipelines/executions-and-logs/download-logs.md): Download logs from pipeline executions for offline analysis.
- [RBAC in Harness](../../../../harness-ai/use-harness-platform/platform-access-control.md): Understand role-based access control for managing pipeline permissions.

| [Previous Download execution logs](../../../../harness-ai/use-harness-platform/pipelines/executions-and-logs/download-logs.md) | [Next Manage pipeline executions](../../../../harness-ai/use-harness-platform/pipelines/executions-and-logs/executions-management.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can enable public access to pipeline executions, allowing you to share execution URLs with users who do not have Harness accounts. When you enable this feature, pipeline executions for pipelines marked for public view become accessible without requiring sign-in to Harness.
- When you mark a pipeline for public view, console logs for all steps in the pipeline are also publicly accessible.
- This feature requires the `PL_ALLOW_TO_SET_PUBLIC_ACCESS` feature flag. Contact [Harness Support](mailto:support@harness.io) to enable it.