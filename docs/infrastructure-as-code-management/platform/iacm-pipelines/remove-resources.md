---
title: "remove-resources"
path: /infrastructure-as-code-management/platform/iacm-pipelines/remove-resources.md
depth: 3
in_degree: 0
out_degree: 2
images_b64: 0
---
## Use caseDirect link to heading(use-case)

A common scenario is when a new team takes over the management of a resource. For example:
- Team A currently manages the resource using one state file.
- The resource needs to remain live and operational but should now be managed by Team B using a different state file.

## ChallengesDirect link to heading(challenges)

Previously, users needed to manually edit state files and update Terraform code. However:
- Removing the resource from the Terraform code and re-applying \(terraform apply\) would destroy the resource.
- This process was error-prone and could result in downtime.

## SolutionDirect link to heading(solution)

The removed and import commands streamline this process, ensuring resources remain live and operational while transitioning between state files.

## Step-by-step guideDirect link to heading(step-by-step-guide)
1. Removing the Resource from the Current State File Add the removed block to your Terraform code to detach the resource from the current state file.

Example:

This ensures Terraform no longer tracks the resource in the current state file.
1. Importing the Resource into the New State File Use the import command to bring the resource into the new state file managed by another team.

Example command:

Ensure the resource configuration matches the live infrastructure before running this command.
1. Validation After importing, run terraform plan to confirm the state matches the actual infrastructure. Apply any necessary updates to the Terraform configuration.

Removed Resources in Harness IaCM

## Use removed blocks for already-deleted resourcesDirect link to heading(use-removed-blocks-for-already-deleted-resources)

The `removed` block can also fix `plan-destroy` failures when a resource has already been deleted from the platform \(for example, a Harness resource that returns 404 during a Terraform state refresh\).

The `removed` block requires Terraform 1.7 or later, or OpenTofu 1.7 or later. When Terraform encounters a resource in state that no longer exists in the remote API, the provider may return a fatal error instead of gracefully removing it. Adding a `removed` block tells Terraform to drop the resource from state without attempting an API delete.

After adding this block, run `plan-destroy` again. Terraform skips the deleted resource and proceeds with destroying the remaining infrastructure.

`LIFECYCLE { DESTROY = FALSE }`**IS REQUIRED**

The `lifecycle { destroy = false }` directive is required. Without it, Terraform attempts a DELETE API call on a resource that already returns 404, causing the destroy plan to fail again.

## Best practicesDirect link to heading(best-practices)
- Always back up your state file before making changes.
- Communicate clearly with teams involved in the migration to avoid conflicts.
- Use version control to track changes to Terraform configuration files.

## Additional resourcesDirect link to heading(additional-resources)
- [OpenTofu resource syntax](https://opentofu.org/docs/language/resources/syntax/#removing-resources): explains resources types, behavior and removal.
- : lists supported CLI commands including the import command.

| [Previous Default Pipelines](../../../infrastructure-as-code-management/platform/iacm-pipelines/default-pipelines.md) | [Next Custom images](../../../infrastructure-as-code-management/platform/iacm-pipelines/plugin-images.md) |

Last updated 24 days ago

Was this helpful?
```
removed {
 from = aws_instance.<instance_name>
}
```
```
resource "aws_instance" "imported_instance" {
 # Values will be filled in after import
 ami      = ""
 instance_type = ""
 tags     = {}
}

import {
 to = aws_instance.imported_instance
 id = "i-abcd1234"
}
```
```
import {
 to = aws_instance.example
 id = "i-abcd1234"
}

resource "aws_instance" "example" {
 name = "hashi"
 # (other resource arguments...)
}
```
```
removed {
 from = module.example.harness_platform_idp_catalog_entity.this

 lifecycle {
  destroy = false
 }
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Sometimes, scenarios arise where infrastructure resources, like an AWS EC2 instance, need to be "forgotten" by OpenTofu or Terraform. Perhaps a new team is taking over management, or the resource no longer fits within your current OpenTofu workflows. In these cases, you want to remove the resource from your state file without destroying it. The resource should remain live and active, but OpenTofu should no longer manage it.

This guide explains how to safely remove such resources from your current state file and import them into a new one, ensuring no downtime or unintended consequences. With the removed and import commands, you can seamlessly transition resources between teams or workflows while keeping them operational.