---
title: "execution-controls"
path: /harness-platform/new-experience/harness-pipelines/overview/execution-controls.md
depth: 4
in_degree: 8
out_degree: 8
images_b64: 0
---
## Available controlsDirect link to heading(available-controls)

Control

What it does

[**Strategy**](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md)

Runs a stage or step multiple times with a matrix, for loop, or while loop.

[**Concurrency**](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/concurrency.md)

Limits how many strategy instances run at the same time.

[**On failure**](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md)

Defines what Harness does when a stage or step fails: abort, retry, ignore, mark as success, or request intervention.

[**Conditional execution**](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/conditional-execution.md)

Skips a stage or step unless a condition evaluates to `true`.

[**Timeout**](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/timeout.md)

Sets the maximum time a stage or step can run before Harness terminates it.

[**Policy enforcement**](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/policy-enforcement.md)

Attaches policy sets that Harness evaluates after a step completes.

## Next stepsDirect link to heading(next-steps)
- Go to [Stages](../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md) to review the stage configuration sections.
- Go to [Steps](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) to review the advanced settings available on every step.

| [Previous Kubernetes and Helm steps](../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/kubernetes.md) | [Next Strategy](../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/strategy.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Execution controls configure how and when a stage or step runs. You set them in the **Execution controls** section of a stage, or in the **Advanced** section of a step. You set **Policy enforcement** in the **Advanced** section of a step.