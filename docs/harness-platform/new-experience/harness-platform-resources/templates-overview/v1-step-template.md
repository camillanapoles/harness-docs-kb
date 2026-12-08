---
title: "v1-step-template"
path: /harness-platform/new-experience/harness-platform-resources/templates-overview/v1-step-template.md
depth: 4
in_degree: 5
out_degree: 6
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)
- **V1 pipeline access:** A project with V1 pipelines enabled. Go to the [V1 pipelines overview](../../../../harness-platform/new-experience/harness-pipelines/overview.md) to enable V1 in your project.
- **Connector for the runtime image:** A container connector for the image your step uses \(for example, `docker_hub_anonymous`\). Go to the [connectors reference](../../../../harness-platform/new-experience/harness-platform-resources/connectors.md) to configure one.
- **Permissions:** Create and Edit on Templates. Go to the [RBAC in Harness](../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control.md) to configure roles.
* * *

### Author the step templateDirect link to heading(author-the-step-template)

Define the template under the top-level `template` key with a single `step` block. The body of `step` is identical to a step you would write inline in a pipeline.

```
template:
 step:
  run:
   script: |-
    pnpm build
    pnpm test
   container:
    image: nodejs:latest
    connector: docker_hub_anonymous
```
To make the template configurable, declare inputs under `template.inputs` and reference them with the `${{ inputs.<name> }}` expression.
* * *

### Create the template in HarnessDirect link to heading(create-the-template-in-harness)
1. In your project, go to **Resources** and select **Templates**.
2. Select **New Template**. The **Select Template Type** dialog opens. Select **Step Template**.
3. The **Create template** dialog opens. Fill in the following fields:
  - **Name** — a human-readable label for the template.
  - **Version label** — the version string consumers reference in `uses` \(for example, `v1`\).
  - **Storage** — where the template is stored. Select **Inline** to store it in Harness. To store it in a Git provider, select **Harness Code**, **GitHub**, **GitLab**, **Bitbucket**, **Azure Repos**, or **Git** and connect the relevant repository.
  - Optionally expand **Metadata** to add a description and tags.
4. Select **Start**. The template YAML editor opens.
5. Paste or author your step template YAML in the editor, then save.
* * *

### Store the templateDirect link to heading(store-the-template)

Choose where the template is versioned.
- **Harness-managed:** Save the template in the Harness platform. Versions are created and promoted in Harness.
- **Git-stored:** Commit the template to a Git repository. The Git tag, branch, or commit determines the resolved version.

Go to the [V1 Template Library overview](../../../../harness-platform/new-experience/harness-platform-resources/templates-overview.md) to compare storage modes.
* * *

### Reference the template from a pipelineDirect link to heading(reference-the-template-from-a-pipeline)

Reference a step template from inside a step list using the `template` block. Set `uses` to `<scope>.<name>@<version>` and supply input values under `with`.

If you omit the version suffix, the pipeline resolves to the latest stable version at execution time.
* * *

### Next stepsDirect link to heading(next-steps)

A step template solves the single-step case. When several steps always run together, group them into one reusable unit instead. Go to the [step group template guide](../../../../harness-platform/new-experience/harness-platform-resources/templates-overview/v1-step-group-template.md) to bundle multiple steps. Go to the [stage template guide](../../../../harness-platform/new-experience/harness-platform-resources/templates-overview/v1-stage-template.md) to standardize a complete stage.

| [Previous Templates](../../../../harness-platform/new-experience/harness-platform-resources/templates-overview.md) | [Next Step Group Template](../../../../harness-platform/new-experience/harness-platform-resources/templates-overview/v1-step-group-template.md) |

Last updated 6 days ago

Was this helpful?
```typescript
template:
 inputs:
  version:
   type: string
   default: latest
 step:
  run:
   container: node:${{ inputs.version }}
   script:
    - npm install
    - npm test
```
```
pipeline:
 stages:
  - steps:
    - template:
      uses: account.docker@1.0.0
      with:
       push: true
       tags: latest
       repo: harness/hello-world
```
```
pipeline:
 stages:
  - steps:
    - template:
      uses: account.docker
      with:
       push: true
       tags: latest
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

A step template captures one reusable step that you can drop into any V1 pipeline. Use it for a self-contained unit of work, such as a build, a script, or a single deployment action.