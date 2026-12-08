---
title: "blank-canvas"
path: /harness-platform/new-experience/harness-pipelines/overview/overview/blank-canvas.md
depth: 5
in_degree: 2
out_degree: 2
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- When to use a Blank canvas stage instead of a typed starting point like Build or Deploy
- What configuration sections are available on a blank canvas stage
- How to add any mix of step types to a blank canvas stage

## When to use blank canvasDirect link to heading(when-to-use-blank-canvas)
- Your stage mixes build and deploy actions and you do not want a type-specific starting layout
- You are building an approval, notification, or governance gate between other stages
- You want full control over which step types and configurations to add without any scaffolding
- You are assembling a stage from a set of custom script or plugin steps

## What you configureDirect link to heading(what-you-configure)

A blank canvas stage has no pre-filled sections. You configure everything from scratch:

Section

What you configure

**Steps**

Add steps manually from the step library: run scripts, approvals, HTTP calls, plugins, and more

**Inputs & outputs**

Define any stage-level inputs, outputs, and environment variables the steps depend on

**Execution controls**

Set failure strategy, looping strategy, conditional execution, and timeout

**Runtime Environment**

Choose the platform, runtime type, and any shared paths

## Next stepsDirect link to heading(next-steps)
- Go to [Steps overview](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1.md) to review the full list of step types you can add to any stage.
- Go to [Stage overview](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md) to understand how stages work and how to add them to a pipeline.

| [Previous Stages](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md) | [Next Build](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/build.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A **Blank canvas** stage starts with no pre-configured sections. Use it when your stage does not fit neatly into a Build or Deploy pattern, for example, a stage that runs approval workflows, executes custom scripts, calls external APIs, or combines actions from multiple modules.

Starting with a blank canvas does not limit what you can do. You can add build steps, deployment steps, or any combination of step types; there are no restrictions on which steps are available or how you use them.