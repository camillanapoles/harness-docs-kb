---
title: "template"
path: /harness-platform/new-experience/harness-pipelines/overview/overview/template.md
depth: 5
in_degree: 2
out_degree: 3
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- What a Template stage is and how it inherits steps and settings from a saved template
- How to add a template stage and fill in its runtime inputs
- How to manage, version, and update templates from the template library

## When to use template stagesDirect link to heading(when-to-use-template-stages)
- Your team has standardized build, test, or deploy workflows that should be reused across pipelines
- You want to enforce consistency: all pipelines use the same security scan, approval gate, or artifact publish pattern
- You need to update a common stage definition in one place and have it reflect everywhere

## How template stages workDirect link to heading(how-template-stages-work)
1. When you add a stage and select **Template**, Harness opens the template library.
2. You browse or search for a stage template and select a version.
3. The stage is created with all the steps and settings defined in the template. Template-managed fields are locked for editing in the pipeline unless the template marks them as runtime inputs.
4. You fill in any runtime inputs the template exposes \(for example, a target environment or image tag\).

## Template inputsDirect link to heading(template-inputs)

Templates can mark specific fields as **runtime inputs**. When you add a template stage to a pipeline, you supply values for those fields either inline \(fixed values\) or leave them as runtime inputs to be provided when the pipeline runs.

## Manage templatesDirect link to heading(manage-templates)

Templates are versioned and can be stored inline or in a remote Git repository. Go to [Templates](../../../../../harness-platform/new-experience/harness-platform-resources/templates-overview.md) to find documentation on:
- Creating and publishing stage templates
- Versioning and stable vs. latest references
- Reconciling pipelines when a template changes
- Remote templates stored in Git

## Next stepsDirect link to heading(next-steps)
- Go to [Stage overview](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview.md) to understand how stages work and how to add them to a pipeline.
- Go to [Templates](../../../../../harness-platform/new-experience/harness-platform-resources/templates-overview.md) to create, version, and manage stage templates.

| [Previous Services and environments](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/deploy/services.md) | [Next Chained pipeline](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/chained-pipeline.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A **Template** stage applies a saved stage template from the Harness template library. Instead of configuring a stage from scratch, you select a template and the stage inherits all of its steps, runtime settings, inputs, and execution controls. Any change to the template propagates to all pipelines that use it after reconciliation.