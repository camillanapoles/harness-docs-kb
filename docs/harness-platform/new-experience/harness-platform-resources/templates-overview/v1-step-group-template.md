---
title: "v1-step-group-template"
path: /harness-platform/new-experience/harness-platform-resources/templates-overview/v1-step-group-template.md
depth: 4
in_degree: 3
out_degree: 6
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)
- **V1 pipeline access:** A project with V1 pipelines enabled. Go to the [V1 pipelines overview](../../../../harness-platform/new-experience/harness-pipelines/overview.md) to enable V1 in your project.
- **Connector for the runtime image:** A container connector for each image referenced in the group. Go to the [connectors reference](../../../../harness-platform/new-experience/harness-platform-resources/connectors.md) to configure one.
- **Permissions:** Create and Edit on Templates. Go to the [RBAC in Harness](../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control.md) to configure roles.
* * *

### Author the step group templateDirect link to heading(author-the-step-group-template)

Define the template under the top-level `template` key with a `group` block. Each entry under `steps` is a regular V1 step.

```
template:
 group:
  steps:
   - name: test
    id: test
    run:
     script: pnpm test
     container:
      image: nodejs:latest
      connector: docker_hub_anonymous
   - name: build
    id: build
    run:
     script: pnpm build
     container:
      image: nodejs:latest
      connector: docker_hub_anonymous
```
Steps inside a group share the group's execution context. They run in the declared order unless you set a parallel strategy on individual steps.

To make the group configurable, declare inputs under `template.inputs` and reference them with `${{ inputs.<name> }}` inside any step.
* * *

### Create the template in HarnessDirect link to heading(create-the-template-in-harness)
1. In your project, go to **Resources** and select **Templates**.
2. Select **New Template**. The **Select Template Type** dialog opens. Select **Step Group Template**.
3. The **Create template** dialog opens. Fill in the following fields:
  - **Name** — a human-readable label for the template.
  - **Version label** — the version string consumers reference in `uses` \(for example, `v1`\).
  - **Storage** — where the template is stored. Select **Inline** to store it in Harness. To store it in a Git provider, select **Harness Code**, **GitHub**, **GitLab**, **Bitbucket**, **Azure Repos**, or **Git** and connect the relevant repository.
  - Optionally expand **Metadata** to add a description and tags.
4. Select **Start**. The template YAML editor opens.
5. Paste or author your step group template YAML in the editor, then save.
* * *

### Store the templateDirect link to heading(store-the-template)

Choose where the template is versioned.
- **Harness-managed:** Save the template in the Harness platform. Versions are created and promoted in Harness.
- **Git-stored:** Commit the template to a Git repository. The Git tag, branch, or commit determines the resolved version.

Go to the [V1 Template Library overview](../../../../harness-platform/new-experience/harness-platform-resources/templates-overview.md) to compare storage modes.
* * *

### Reference the template from a pipelineDirect link to heading(reference-the-template-from-a-pipeline)

Reference a step group template from inside a step list with the `template` block. Set `uses` to `<scope>.<name>@<version>` and pass input values under `with`. The group is expanded inline at runtime; the steps run as a group inside the parent stage.

If you omit the version suffix, the pipeline resolves to the latest stable version at execution time.
* * *

### Next stepsDirect link to heading(next-steps)

A step group template covers a fixed sequence of steps inside a stage. When you also want to standardize stage-level settings \(such as inputs, environment, or failure strategy\), use a stage template instead. Go to the [stage template guide](../../../../harness-platform/new-experience/harness-platform-resources/templates-overview/v1-stage-template.md) to author a stage template.

| [Previous Step Template](../../../../harness-platform/new-experience/harness-platform-resources/templates-overview/v1-step-template.md) | [Next Stage Template](../../../../harness-platform/new-experience/harness-platform-resources/templates-overview/v1-stage-template.md) |

Last updated 6 days ago

Was this helpful?
```typescript
template:
 inputs:
  version:
   type: string
   default: latest
 group:
  steps:
   - name: install
    id: install
    run:
     container: node:${{ inputs.version }}
     script: npm install
   - name: test
    id: test
    run:
     container: node:${{ inputs.version }}
     script: npm test
```
```
pipeline:
 stages:
  - steps:
    - template:
      uses: account.node-build@1.0.0
      with:
       version: "20"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A step group template bundles an ordered set of steps into a single reusable unit. Use it when several steps always run together, such as build and test, or scan and publish.