---
title: "local-cli-plan"
path: /infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/local-cli-plan.md
depth: 4
in_degree: 3
out_degree: 5
images_b64: 0
---
## What you will learnDirect link to heading(what-you-will-learn)
- How local CLI plans work with OpenTofu workspaces
- Which OpenTofu version and state backend Harness uses during plan execution
- What remains the same and what changes between local CLI plans and Git-triggered plans
- Where to find plan results after execution
* * *

## How local CLI plans workDirect link to heading(how-local-cli-plans-work)

When you run `harness execute workspace` from your local machine, the following workflow executes:

Each step in this workflow:
1. **Working directory:** The CLI uploads your current working directory contents to Harness temporary storage.
2. **Harness CLI uploads code:** Your local files are transferred to Harness.
3. **Workspace:** Harness identifies which OpenTofu workspace to use based on the command flags or `.harness/workspace.yaml` configuration.
4. **Default plan pipeline:** The workspace's configured default plan pipeline is triggered automatically.
5. **OpenTofu plan execution:** The pipeline executes the plan using the workspace's configured OpenTofu version and remote state backend.
6. **Results:** Plan output appears in the Harness UI pipeline logs.

The primary difference from a Git-triggered plan is the source of the configuration code. Local CLI plans use your working directory, while Git-triggered plans pull from a repository. The OpenTofu version, state backend, and workspace configuration remain the same in both cases.
* * *

## Local CLI plan vs Git-triggered planDirect link to heading(local-cli-plan-vs-git-triggered-plan)

The following table shows what stays the same and what changes between local CLI plans and Git-triggered pipeline runs:

Aspect

Local CLI plan

Git-triggered plan

Code source

Working directory

Git repository

OpenTofu version

Workspace version setting

State backend

Workspace remote state

Workspace configuration

Workspace connectors and secrets

Workspace variables

From the perspective of OpenTofu execution, the primary difference is the source of the configuration code. The OpenTofu version, state backend, and workspace configuration remain the same. This means you can iterate quickly on local code while maintaining the same execution environment as your Git-triggered pipeline runs.
* * *

## Run a local planDirect link to heading(run-a-local-plan)

Run the following command from the root of your OpenTofu working directory:

**BEFORE YOU BEGIN**

Before you run a local plan, make sure you have a [default plan pipeline configured](../../../../infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/default-pipelines.md) in your OpenTofu workspace and the [Harness CLI installed and authenticated](../../../../harness-platform/use-harness-cli/harness-cli/install-and-upgrade.md). OpenTofu does not need to be installed locally because the plan executes remotely through Harness.

Go to [Local CLI Plan](../../../../infrastructure-as-code-management/use-iacm/iacm-cli-commands/cli-iacm-plan.md) to view the complete command reference, configuration options, authentication details, and limitations.
* * *

## How the workspace affects plan executionDirect link to heading(how-the-workspace-affects-plan-execution)

When the default plan pipeline runs, Harness uses the OpenTofu version configured in your workspace settings. If you update the workspace OpenTofu version, subsequent local plans will use the new version.

The plan executes using the workspace configuration, including the configured state backend. Both local CLI plans and Git-triggered pipeline runs use the same workspace configuration, ensuring consistency across execution types.

The plan uses the connectors and secrets configured for the workspace. This means you do not need to store provider credentials on your local machine to run plans.
* * *

## Review resultsDirect link to heading(review-results)

After the pipeline completes, go to the execution URL printed by the CLI command to view the plan output. The pipeline logs display the full plan output, including resource additions, modifications, and deletions.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

OpenTofu Local CLI plan fails in remote execution with missing provider credentials in Harness IaCM

The remote plan uses secrets stored in the workspace, not your local environment variables. Verify the workspace has the required provider credentials configured as connectors or secrets.
* * *

## Next stepsDirect link to heading(next-steps)

As your infrastructure grows, you may need to reorganize workspaces or transfer resource ownership between teams. Learn how to migrate resources between workspaces without recreating infrastructure.

Go to [Remove and import resources with OpenTofu](../../../../infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/remove-import-resources.md) to transfer resource management between workspaces without downtime.

| [Previous Plugin Commands](../../../../infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/plugin-commands.md) | [Next Remove and Import Resources](../../../../infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/remove-import-resources.md) |

Last updated 1 month ago

Was this helpful?
```
harness execute workspace <workspace_id>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can validate OpenTofu changes locally by using the Harness CLI. Instead of running `tofu plan` on your machine, Harness uploads your working directory and executes the plan using the OpenTofu version, state backend, and workspace configuration associated with your OpenTofu workspace. Pipeline logs display a "Remote Execution" message to indicate the plan ran against your local code rather than a Git repository.