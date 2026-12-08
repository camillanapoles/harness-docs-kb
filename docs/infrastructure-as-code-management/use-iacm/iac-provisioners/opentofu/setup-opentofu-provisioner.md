---
title: "setup-opentofu-provisioner"
path: /infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/setup-opentofu-provisioner.md
depth: 4
in_degree: 1
out_degree: 12
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Before you continue, make sure the following are in place:
- **Completed the quickstart:** You have created a workspace, built a pipeline, and run your first provision. Go to to complete the quickstart.
- **OpenTofu configuration files:** Your Git repository contains at least one `.tf` file that declares infrastructure resources.
- **Pipeline permissions:** View, Create/Edit, and Execute permissions for Pipelines. Go to [RBAC in Harness](../../../../harness-platform/use-harness-platform/platform-access-control.md) to review permissions.
- **Secret management access:** Permissions to create and manage secrets in Harness. Go to [Harness Secret Manager](../../../../harness-platform/use-harness-platform/secrets/secrets-management/harness-secret-manager-overview.md) to understand secret management.
* * *

## Verify your provisioned infrastructureDirect link to heading(verify-your-provisioned-infrastructure)

You ran your provision pipeline in the and the apply step completed. Now verify that infrastructure was provisioned correctly in both Harness and your cloud provider.

**VERIFICATION BEST PRACTICE**

Always verify infrastructure in both Harness and your cloud provider console after provisioning. This confirms that the state in Harness matches what actually exists in your cloud account.

To verify your provisioned infrastructure, do the following:
1. Navigate to your workspace in the **Workspaces** view.
2. Select the **Resources** tab to see the infrastructure resources managed by this workspace.
3. Review the list of resources created during the apply operation.
4. Log in to your cloud provider console and verify that the resources exist:
  - **AWS:** Check the relevant service console \(EC2, VPC, S3\) for newly created resources.
  - **Azure:** Navigate to the resource group specified in your configuration.
  - **GCP:** Review the project and region where resources were created.
* * *

## Add approval gatesDirect link to heading(add-approval-gates)

Your pipeline currently runs automatically from plan to apply. In production, you want to review changes before they take effect.

### Why you need approval gatesDirect link to heading(why-you-need-approval-gates)

Approval gates prevent unintended infrastructure changes by requiring manual review. With approval gates, you can:
- Review what will change by reading the plan output before it executes.
- See estimated costs \(if cost estimation is enabled\) before committing to changes.
- Reject dangerous changes before they affect your infrastructure.
- Create an audit trail of who approved each infrastructure change.

The most common pattern is to add an approval step between plan and apply operations.

### Add an approval stepDirect link to heading(add-an-approval-step)

Add Approval step to your OpenTofu Pipeline in Harness IaCM

To add an approval step to your provision pipeline, do the following:
1. In the Harness UI, navigate to the **Infrastructure** module.
2. Select **Pipelines** and open your OpenTofu provision pipeline.
3. In the Pipeline Studio, locate the **Execution** tab.
4. Click the **\+** icon between the `plan` and `apply` steps.
5. Select **Add Step**.
6. Under **IACM**, select **IACM Approval**.
7. Enter a name for the approval step \(for example, `Review Plan`\).
8. Click **Apply Changes**.

### Configure approval criteriaDirect link to heading(configure-approval-criteria)

Configure who can approve the pipeline and set timeout values.

To configure approval criteria, do the following:
1. In the approval step configuration, select the **Approval** tab.
2. Under **User Groups**, select the user groups authorized to approve this step.
3. Set a **Timeout** value \(the maximum time the pipeline will wait for approval before timing out\).
4. Optionally, configure **Auto-Reject** settings to automatically reject if certain conditions are met.
5. Click **Apply Changes** and save the pipeline.

When the pipeline reaches the approval step, it pauses and displays the plan output. Authorized users receive a notification and can approve or reject the execution from the pipeline view or the Harness mobile app.

**APPROVAL STEPS HOLD RESOURCES**

When a pipeline pauses at an approval step, the underlying compute resources remain allocated until the approval resolves. This consumes compute hours even while waiting. Set reasonable timeout values to avoid unnecessary resource consumption.

### Test your approval gateDirect link to heading(test-your-approval-gate)

To verify that your approval gate works, do the following:
1. Make a small, safe change to your OpenTofu configuration \(such as adding a tag to a resource\).
2. Commit and push the change to your Git repository.
3. Run your provision pipeline.
4. Verify that the pipeline pauses at the approval step and displays the plan output.
5. Review the changes shown in the plan.
6. Click **Approve** to continue the pipeline.
7. Verify that the apply step completes successfully.
* * *

## Enable cost estimationDirect link to heading(enable-cost-estimation)

Cost estimation shows you the financial impact of your OpenTofu changes before you apply them. When enabled, the plan step displays estimated monthly costs for resources being added, modified, or destroyed.

To enable cost estimation on your workspace, do the following:
1. Navigate to your workspace in the **Infrastructure** module.
2. Click **Edit Workspace** \(pencil icon in the top right\).
3. In the **Provisioner** section, toggle **Enable Cost Estimation** to on.
4. Click **Save**.

The next time your pipeline runs a plan operation, cost estimates appear in the plan step logs and in the approval step if you have configured one.

Go to [Cost Estimation](../../../../infrastructure-as-code-management/platform/workspaces/cost-estimation.md) to learn how cost estimation works, review supported resources and providers, and understand estimation limitations.
* * *

## Configure workspace variablesDirect link to heading(configure-workspace-variables)

Workspace variables let you separate configuration from code. Variables declared in your OpenTofu `.tf` files as `variable` blocks can be supplied through the workspace Variables tab.

**OpenTofu example:** If your configuration declares:

Add matching workspace variables:
- **Key:** `aws_region`, **Value:** `us-west-2` \(overrides the default\)
- **Key:** `instance_type`, **Value:** `t3.medium`

For sensitive values like passwords or API keys, toggle **Secret** when adding the variable and select an existing secret from your Harness Secret Manager. Go to [Secrets Management](../../../../harness-platform/use-harness-platform/secrets/secrets-management.md) to learn how to create and manage secrets.

Go to [Connectors and Variables](../../../../infrastructure-as-code-management/platform/iacm-connectors-variables/connectors-variables.md) to learn about workspace variables, environment variables, variable precedence, and variable sets.
* * *

## Understand remote stateDirect link to heading(understand-remote-state)

Harness IaCM automatically configures itself as the remote backend for your OpenTofu state when you create a workspace. You do not need to add a backend block in your `.tf` files. State is encrypted at rest and access is controlled through Harness RBAC permissions.

State locking prevents concurrent modifications. When a provision operation runs, Harness locks the state for that workspace until the operation completes.

Go to [State Management](../../../../infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/state-management.md) to learn about viewing state in the UI, migrating existing state, using external backends, and accessing state locally.
* * *

## Verify your production-ready setupDirect link to heading(verify-your-production-ready-setup)

You have now added approval gates, cost estimation, and variable management to your provisioner. Run through a complete provision cycle to verify everything works together.

### Run a complete provision cycleDirect link to heading(run-a-complete-provision-cycle)

To test your complete setup, do the following:
1. Make a small, safe change to your OpenTofu configuration \(such as modifying a tag or changing an instance type\).
2. Commit and push the change to your Git repository.
3. Run your provision pipeline.
4. Verify that the init and plan steps complete successfully.
5. When the pipeline pauses at the approval step, review:
  - The plan output showing what will change.
  - The cost estimation showing the financial impact.
6. Click **Approve** to continue.
7. Verify that the apply step completes successfully.
8. Check the workspace **Resources** tab to confirm the change is reflected in the state.
9. Verify the change in your cloud provider console.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

OpenTofu init fails with authentication errors to the cloud provider in Harness IaCM

Verify that your cloud provider connector has valid credentials and the necessary permissions to access the target account. Test the connector using the Test Connection feature in the connector settings.

Plan step succeeds but apply step fails with permission denied errors in OpenTofu workspace

The cloud provider connector may have read permissions but lack write permissions. Update the connector credentials to include permissions for creating and modifying resources.

OpenTofu init step hangs or times out in Harness IaCM pipeline

Check delegate connectivity. The delegate running the pipeline must be able to reach the Git repository and the OpenTofu provider registry. Review delegate logs for network errors.

Approval step does not show cost estimation in OpenTofu pipeline

Verify that cost estimation is enabled on the workspace. Go to the workspace settings, edit the workspace, and confirm the Enable Cost Estimation toggle is on in the Provisioner section.

OpenTofu variables not being applied during plan step in Harness IaCM

Ensure variable names in the workspace Variables tab match the variable names declared in your OpenTofu configuration files exactly. Variable names are case-sensitive. Check for typos or extra spaces.

Workspace Resources tab shows no resources after successful apply operation

Wait a few moments for state synchronization to complete. Refresh the page. If resources still do not appear, verify that the apply step completed successfully in the pipeline logs.

State lock is preventing pipeline execution in OpenTofu workspace

Check the workspace Activity tab to see if another pipeline run is active. If no runs are active but the lock persists, an administrator can manually unlock the state from the workspace settings.

Secret variables appear in OpenTofu logs or plan output

Verify that the variable is marked as Secret in the workspace Variables tab. If the variable is not marked as secret, Harness treats it as plain text and may display it in logs. Edit the variable and toggle the Secret option on.
* * *

## Next stepsDirect link to heading(next-steps)

Your OpenTofu provisioner is now configured with production-ready features. Next, learn how Harness stores and manages OpenTofu state across your workspaces.

Go to [State management for OpenTofu](../../../../infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/state-management.md) to understand how state works with OpenTofu in Harness.

| [Previous OpenTofu](../../../../infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu.md) | [Next State Management](../../../../infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/state-management.md) |

Last updated 11 days ago

Was this helpful?
```
variable "aws_region" {
 type  = string
 default = "us-east-1"
}

variable "instance_type" {
 type = string
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You ran your first provision in the . Now add production-ready features like approval gates, cost estimation, and variable management. By the end, your provisioner will be ready to safely manage infrastructure changes.

This section guides you through working with OpenTofu in Harness IaCM. After completing this topic, continue through the following topics in order:
1. **Set up your OpenTofu provisioner** \(this topic\): Add production features to your first workspace.
2. [**State management for OpenTofu**](../../../../infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/state-management.md): Learn how Harness stores and manages OpenTofu state.
3. [**Default pipelines for OpenTofu**](../../../../infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/default-pipelines.md): Configure reusable pipelines for common OpenTofu operations.
4. [**OpenTofu plugin commands**](../../../../infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/plugin-commands.md): Understand what each OpenTofu command does during pipeline execution.
5. [**Local CLI plan for OpenTofu**](../../../../infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/local-cli-plan.md): Speed up development by running plans from your local machine.
6. [**Remove and import resources with OpenTofu**](../../../../infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/remove-import-resources.md): Transfer resource ownership between workspaces without downtime.
7. [**Custom images for OpenTofu**](../../../../infrastructure-as-code-management/use-iacm/iac-provisioners/opentofu/custom-images.md): Build custom images for air-gapped environments or private providers.