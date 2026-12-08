---
title: "policy-enforcement"
path: /harness-platform/new-experience/harness-pipelines/overview/execution-controls/policy-enforcement.md
depth: 5
in_degree: 4
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- Where to attach policy sets to a step
- How a policy evaluation failure relates to the **On failure** control
- Where to learn how to write policies and policy sets

## Before you beginDirect link to heading(before-you-begin)
- Create the policies and policy sets that you want to attach. Go to [Harness Policy As Code overview](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-overview.md) to learn about policies and policy sets.

## Add policy enforcement to a stepDirect link to heading(add-policy-enforcement-to-a-step)

1

### Open the stepDirect link to heading(open-the-step)

In the stage card on the canvas, select the step to open the **Edit step** panel.

2

### Open the Advanced sectionDirect link to heading(open-the-advanced-section)

Select **Advanced**, and then find **Policy enforcement**.

3

### Add the policy setsDirect link to heading(add-the-policy-sets)

Under **Policy enforcement**, select **Add**, and then select the policy sets to evaluate after the step completes.

4

### Update the stepDirect link to heading(update-the-step)

Select **Update step** to apply the change.

## Handle a policy evaluation failureDirect link to heading(handle-a-policy-evaluation-failure)

When a policy evaluation fails, the failure type is `policy-evaluation`. Use the **On failure** control to choose what Harness does for that failure type. Go to [On failure](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md) to review the failure types and actions.

## Next stepsDirect link to heading(next-steps)
- Go to [Execution controls](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls.md) to review the other controls that you can set on a stage or step.
- Go to [On failure](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/on-failure.md) to choose the action for a `policy-evaluation` failure.
- Go to to review the other advanced settings on a step.
- Go to [Harness Policy As Code overview](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-overview.md) to create and manage policies and policy sets.

| [Previous Timeout](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls/timeout.md) | [Next Pipeline settings](../../../../../harness-platform/new-experience/harness-pipelines/overview/pipeline-settings.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**Policy enforcement** attaches policy sets to a step. Harness evaluates the policy sets after the step completes. You set it in the **Advanced** section of a step.