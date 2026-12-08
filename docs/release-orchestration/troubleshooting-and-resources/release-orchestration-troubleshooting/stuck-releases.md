---
title: "stuck-releases"
path: /release-orchestration/troubleshooting-and-resources/release-orchestration-troubleshooting/stuck-releases.md
depth: 3
in_degree: 5
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)

This topic helps you resolve stuck releases by covering the following:
## Signs of stuck releasesDirect link to heading(identifying-stuck-releases)

Watch for the following signs that a release is stuck.

**Signs of a stuck release**
- **No progress**: no progress for an extended period.
- **Pending status**: stuck.
- **Waiting**: waiting for dependencies.
- **Blocked**: blocked by approvals.

## Common causesDirect link to heading(common-causes)

The following issues most often cause a release to get stuck.

Dependency issues

Dependencies are not met:
- **Failed dependencies**: dependencies failed.
- **Blocked activities**: an activity is waiting on a prior activity to complete.

Approval issues

Approvals are blocking the release:
- **Pending approvals**: approvals are pending.
- **Missing approvers**: approvers are not assigned.

## ResolutionDirect link to heading(resolution)

Resolve the underlying dependency or approval issue so the release can proceed.

**Dependency resolution**
- **Check status**: check dependency status.
- **Fix and continue**: fix the underlying issue \(e.g., a pipeline error\) and resume execution.
- **Retry or ignore**: retry a failed activity or ignore it and continue \(based on your process requirements\).

**Approval resolution**
- **Check approvals**: check approval status.
- **Assign approvers**: assign approvers.
- **Complete sign-off**: complete the manual activity by recording inputs or sign off so the release can proceed.

## Related topicsDirect link to heading(related-topics)

Go to the following topics for related troubleshooting guidance.
- [Common issues](../../../release-orchestration/troubleshooting-and-resources/release-orchestration-troubleshooting/common-issues.md)
- [Action Center](../../../release-orchestration/use-release-orchestration/release-orchestration-action-center/action-center.md): Find pending approvals and tasks that block releases.
- [Execution failures](../../../release-orchestration/troubleshooting-and-resources/release-orchestration-troubleshooting/execution-failures.md)
- [Variable mapping errors](../../../release-orchestration/troubleshooting-and-resources/release-orchestration-troubleshooting/variable-mapping-errors.md)

| [Previous Execution Failures](../../../release-orchestration/troubleshooting-and-resources/release-orchestration-troubleshooting/execution-failures.md) | [Next Variable Mapping Errors](../../../release-orchestration/troubleshooting-and-resources/release-orchestration-troubleshooting/variable-mapping-errors.md) |

Last updated 25 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Stuck releases are releases that are not progressing. This topic helps identify and resolve them.