---
title: "remove-import-resources"
path: /infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/remove-import-resources.md
depth: 4
in_degree: 4
out_degree: 4
images_b64: 0
---
## What you will learnDirect link to heading(what-you-will-learn)
- OpenTofu version requirements for import and removed blocks
- How to transfer resource ownership between OpenTofu workspaces in Harness
- How to verify state changes after import or removal operations
- What a `removed` block actually changes — and what it does not
- How to resolve an "already exists in state" error during import
- Where to find OpenTofu syntax documentation for these blocks
* * *

## Version requirementsDirect link to heading(version-requirements)

Block type

Minimum OpenTofu version

Purpose

`import`

1.6\+

Add existing infrastructure to OpenTofu state

`removed`

1.7\+

Remove resources from state without destroying infrastructure

Go to [What is supported](../../../../infrastructure-as-code-management/troubleshooting-and-resources/whats-supported.md) to review the OpenTofu versions supported by Harness IaCM.
* * *

## Transfer resource ownership between workspacesDirect link to heading(transfer-resource-ownership-between-workspaces)

The most common workflow combines `removed` and `import` blocks to transfer resource management between workspaces without downtime. This is useful when reorganizing teams, splitting monolithic workspaces, or consolidating infrastructure management.

### Transfer workflowDirect link to heading(transfer-workflow)

The workflow has two phases:
1. **Remove from source workspace:**
  - Add a `removed` block to the source workspace configuration
  - Run a provision pipeline in the source workspace
  - The resource is removed from the source workspace state
  - The actual infrastructure remains running
2. **Import into destination workspace:**
  - Add an `import` block and resource configuration to the destination workspace
  - Run a provision pipeline in the destination workspace
  - The resource is added to the destination workspace state
  - The actual infrastructure remains running

### No infrastructure is created or destroyed during this process. Only the state files change.Direct link to heading(no-infrastructure-is-created-or-destroyed-during-this-process-only-the-state-files-change)
* * *

## Import resources into an OpenTofu workspaceDirect link to heading(import-resources-into-an-opentofu-workspace)

Add an `import` block to your OpenTofu configuration and run a provision pipeline in Harness.

Example OpenTofu configuration:

When the provision pipeline runs, the plan output displays the import operation. During apply, OpenTofu adds the resource to the workspace state without modifying the actual infrastructure.

Go to [OpenTofu import documentation](https://opentofu.org/docs/language/import/) to learn about import block syntax and provider-specific ID formats.
* * *

## Remove resources from an OpenTofu workspaceDirect link to heading(remove-resources-from-an-opentofu-workspace)

Add a `removed` block to your OpenTofu configuration and run a provision pipeline in Harness.

When the provision pipeline runs, the plan output displays the removal operation. During apply, OpenTofu updates the state file to remove the resource without making API calls to destroy infrastructure. The actual infrastructure remains running.

Go to [OpenTofu removed block documentation](https://opentofu.org/docs/language/resources/syntax/#removing-resources) to learn about removed block syntax and lifecycle options.
* * *

## Verify state changesDirect link to heading(verify-state-changes)

After running a provision pipeline with `import` or `removed` blocks, verify the state changes in the Harness UI.

### Resources tabDirect link to heading(resources-tab)

Go to the workspace **Resources** tab to view the current resource inventory. After the pipeline completes, verify that imported resources appear in the list and removed resources no longer appear.

### Pipeline logsDirect link to heading(pipeline-logs)

Review the plan and apply logs to see the import or removal operations. The plan output displays which resources will be imported or removed. The apply logs confirm the state update completed successfully.

### State file \(advanced\)Direct link to heading(state-file-advanced)

If you need to inspect the raw state, go to the workspace **State** tab to download the current state file. Imported resources appear in the state JSON. Removed resources do not appear in the state JSON.
* * *

## What removal and import actually changeDirect link to heading(what-removal-and-import-actually-change)

Understanding what each operation affects helps prevent accidental changes.

`removed`**block \(OpenTofu state only\)**

A `removed` block with `lifecycle { destroy = false }` removes the resource entry from the OpenTofu state file. It does **not** delete the cloud resource and does **not** remove the `.tf` configuration block that describes the resource. After removal, the resource still exists in your cloud account, and its `.tf` definition still exists in your code. If you run a plan again without also removing the `.tf` block, OpenTofu will propose to re-create the resource.

**Removing a Terraform variable**

Removing or unsetting a Terraform variable does not affect state. It only changes what value is passed to plan and apply. If the variable had a `default` in your HCL, that default is used instead. If it had no default and no value, the plan fails. State entries for resources that used the variable are untouched.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Import fails with "resource already exists in state"

The error means the resource address in your `import` block already has an entry in the workspace state. OpenTofu refuses to import into an address that is already tracked.

There are two common causes:
1. **A previous import pipeline succeeded.** The resource is already in state. Remove the `import` block and run a normal plan to confirm the state matches the configuration.
2. **The resource is in the wrong workspace.** A different workspace already tracks this resource. Use a `removed` block in that workspace to detach it from state before importing into the current workspace.

If the resource is tracked in another workspace, use a `removed` block in that workspace to detach it from state before re-running the import pipeline. Go to [State migration](../../../../infrastructure-as-code-management/use-iacm/remote-backends/state-migration.md) to review supported state-management workflows.

Go to [State migration](../../../../infrastructure-as-code-management/use-iacm/remote-backends/state-migration.md) for instructions on accessing and uploading workspace state.
* * *

## Next stepsDirect link to heading(next-steps)

If your organization requires private providers, air-gapped environments, or additional tooling beyond what the default images provide, you can build custom plugin images.

Go to [Custom images for OpenTofu](../../../../infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/custom-images.md) to learn when and how to use custom images with OpenTofu workspaces.

| [Previous Local CLI Plan](../../../../infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/local-cli-plan.md) | [Next Custom Images](../../../../infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/custom-images.md) |

Last updated 1 month ago

Was this helpful?
```
import {
 to = aws_instance.example
 id = "i-abcd1234"
}

resource "aws_instance" "example" {
 ami      = "ami-0c55b159cbfafe1f0"
 instance_type = "t2.micro"
}
```
```
removed {
 from = aws_instance.example
 lifecycle {
  destroy = false
 }
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

OpenTofu 1.6\+ provides declarative `import` blocks to bring existing infrastructure under OpenTofu management, and OpenTofu 1.7\+ provides `removed` blocks to detach resources from state without destroying them. When you run a provision pipeline in Harness, OpenTofu processes these blocks as part of the pipeline execution and updates the workspace state stored in your remote backend.

One workspace can remove a resource from its state while another workspace imports the same resource into its state. The actual infrastructure remains running throughout the entire process.