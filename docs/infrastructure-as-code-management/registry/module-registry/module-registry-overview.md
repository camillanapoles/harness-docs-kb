---
title: "module-registry-overview"
path: /infrastructure-as-code-management/registry/module-registry/module-registry-overview.md
depth: 3
in_degree: 5
out_degree: 8
images_b64: 0
---
## What you will learnDirect link to heading(what-you-will-learn)

By the end of this page, you will understand:
- **How a Git tag becomes a module version**: How a new Git tag triggers the onboarding pipeline and creates a versioned, discoverable entry in the registry.
- **How Harness processes and stores modules**: How Harness packages each tagged commit as a ZIP artifact and extracts structured metadata including inputs, outputs, resources, and documentation.
- **How teams consume registered modules**: How engineers find modules in the catalog, inspect version details, and reference a specific version from their workspace configurations.
- **The module lifecycle stages**: The end-to-end flow from structuring your repository to testing, managing versions, and governing module usage.
* * *

## How the Module Registry worksDirect link to heading(how-the-module-registry-works)

When you push a Git tag to a module repository, a Harness pipeline triggers and onboards that tag as a new module version. The pipeline fetches the tagged commit, packages it as a ZIP artifact, and registers the version in the catalog. If you enable auto-sync, every subsequent tag you push triggers the pipeline automatically so the registry stays current without manual re-registration.

During onboarding, Harness parses each module version and extracts structured metadata: variable definitions, outputs, provisioned resources, submodule declarations, and README documentation. This metadata is stored alongside the artifact so teams can review what a module does before they reference it. Because the artifact is stored independently of your Git repository, workspace executions fetch and use the module without requiring Git credentials at runtime.

Teams discover modules through the registry catalog, filter by scope \(account, organization, or project\), and inspect available versions alongside their parsed documentation. To consume a module, a workspace configuration references the registry source address with a specific version. Harness resolves and authenticates that source automatically when the workspace runs.
* * *

## The module workflowDirect link to heading(the-module-workflow)

The Module Registry follows a lifecycle from preparing a module in Git to governing how your teams use approved versions.

Stage

What you do

[Set Up a Module](../../../infrastructure-as-code-management/registry/module-registry/module-structure.md)

Prepare an OpenTofu or Terraform module repository with the required file structure so the registry can parse it.

[Register a Module](../../../infrastructure-as-code-management/registry/module-registry/module-registry.md)

Register the module from a Git repository, configure the onboarding pipeline and auto-sync, and publish tagged versions as artifacts.

[Explore and Use a Module](../../../infrastructure-as-code-management/registry/module-registry/registered-module-settings.md)

Browse module versions and parsed metadata, then reference a version from your OpenTofu or Terraform configuration.

[Test a Module](../../../infrastructure-as-code-management/registry/module-registry/module-registry-testing.md)

Validate new module versions with automated test pipelines before teams adopt them.

[Manage Version Lifecycle](../../../infrastructure-as-code-management/registry/module-registry/module-version-lifecycle-management.md)

Apply version lifecycle tiers and enforce upgrade policies in Harness pipelines.

[Govern Module Usage](../../../infrastructure-as-code-management/registry/module-registry/module-governance.md)

Apply OPA policies to control which modules and versions teams can use.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Set Up a Module](../../../infrastructure-as-code-management/registry/module-registry/module-structure.md) to structure your module repository before registering it.
- Go to [Register a Module](../../../infrastructure-as-code-management/registry/module-registry/module-registry.md) to add a module to the registry and configure the onboarding pipeline.
- Go to [Module Artifacts](../../../infrastructure-as-code-management/registry/module-registry/module-registry-artifacts.md) to understand how artifact storage and auto-sync work.

| [Previous Module Registry](../../../infrastructure-as-code-management/registry/module-registry.md) | [Next Set Up a Module](../../../infrastructure-as-code-management/registry/module-registry/module-structure.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Harness IaCM Module Registry is a centralized catalog where you publish, discover, and version reusable OpenTofu or Terraform modules. You use the registry to find approved modules, pin workspaces to specific versions, and reuse infrastructure across projects instead of copying configuration. Module Registry supports Auto Sync and Artifact storage, so new versions onboard automatically through your Harness pipelines. Go to [Module Artifacts](../../../infrastructure-as-code-management/registry/module-registry/module-registry-artifacts.md) to understand how artifact storage and auto-sync work.

The **Module Registry** is available in Account, Organization, and Project settings, and each one lists only the modules registered at that scope. Go to for how scoped visibility and navigation work.