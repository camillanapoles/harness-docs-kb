---
title: "Update the system and install necessary tools"
path: /continuous-delivery/use-continuous-delivery/provision-infrastructure/terraform-infra/terraform-provisioning-with-harness.md
depth: 4
in_degree: 9
out_degree: 11
images_b64: 0
---
# Update the system and install necessary tools
sudo yum update -y
sudo yum install -y curl unzip

# Install Terraform
TERRAFORM_VERSION="1.9.8" # Replace with your desired version
TERRAFORM_URL="https://releases.hashicorp.com/terraform/${TERRAFORM_VERSION}/terraform_${TERRAFORM_VERSION}_linux_amd64.zip"
curl -LO $TERRAFORM_URL
unzip terraform_${TERRAFORM_VERSION}_linux_amd64.zip
sudo install terraform /usr/local/bin/
rm terraform_${TERRAFORM_VERSION}_linux_amd64.zip

# Verify Terraform installation
terraform --version
```csharp
---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness supports [Terraform](https://developer.hashicorp.com/terraform) as an infrastructure provisioner. You can use Terraform configuration files to provision infrastructure as part of your deployment process.

Harness can provision any resource that is supported by Terraform. You can provision target deployment infrastructure dynamically, run ad hoc provisioning tasks, or integrate with Terraform Cloud and Enterprise workspaces.
* * *

## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to choose between for Terraform in Harness.
- How to use to plan, apply, destroy, and rollback infrastructure in your pipelines.
- How to install for local execution.
- How to integrate workspaces with Harness.
* * *

## Before you beginDirect link to heading(before-you-begin)

Before adding Terraform steps to your pipelines, verify the following requirements.
- **Harness project access**: View, Create/Edit, and Execute permissions on Pipelines, Environments, and Infrastructure Definitions. Go to [RBAC in Harness](../../../../harness-platform/use-harness-platform/platform-access-control.md) to configure roles and permissions.
- **Git connector**: A Harness Git connector pointing to your repository containing Terraform configuration files. Go to [Git connector settings reference](../../../../harness-platform/use-harness-platform/connectors/code-repositories/add-a-git-connector/git-connector-settings-reference.md) to configure a Git connector.
- **Harness Delegate**: A delegate installed in an environment that can connect to your infrastructure. Go to [Delegate installation overview](../../../../harness-platform/use-harness-platform/delegates/delegate/install-delegates/overview.md) to install a delegate.
- **Terraform installation**: Terraform must be installed on the delegate for local execution. Go to [Build custom delegate images with third-party tools](../../../../harness-platform/use-harness-platform/delegates/delegate/install-delegates/build-custom-delegate-images-with-third-party-tools.md) to install Terraform on a delegate.
- **Terraform configuration files**: Terraform `.tf` files that define the resources to provision.
* * *

## Provisioning modesDirect link to heading(provisioning-modes)

Harness supports two Terraform provisioning modes:
- : Provision infrastructure as a standalone task without deploying an application in the same flow.
- : Provision the target infrastructure and deploy your application to it in the same stage.

The pipeline steps are configured the same way for both modes. Choose the mode that matches your goal: use ad hoc provisioning to manage infrastructure on its own, and dynamic provisioning to provision and deploy in one stage.

Go to [Provisioning overview](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/provisioning-overview.md) to understand other provisioning options available in Harness.

### Ad hoc provisioningDirect link to heading(a-d-hoc-provisioning)

Ad hoc provisioning lets you provision infrastructure as a standalone workflow without deploying an application in the same flow. This mode is useful to create test environments, set up shared resources, or make infrastructure changes independently of application deployments.

For ad hoc provisioning, add Terraform steps \(Plan, Apply, Destroy, Rollback\) to the **Execution** section of a CD Deploy stage. The steps provision your resources when the stage runs.

Example use cases:
- Provision a shared VPC, subnets, and security groups that other pipelines consume.
- Stand up a temporary test environment for validation, then destroy it in a later step.
- Run a one-time infrastructure change defined in Terraform configuration files.

### Dynamic provisioningDirect link to heading(dynamic-provisioning)

Dynamic provisioning lets you provision the target infrastructure and deploy your application to it in the same stage. For dynamic provisioning, add Terraform steps to the **Environment** section of a CD Deploy stage and map the Terraform outputs to the Infrastructure Definition. Harness then deploys your application to the provisioned infrastructure in the same stage.

Dynamic provisioning uses your Terraform scripts to provision the target deployment infrastructure for the current pipeline stage. Dynamic provisioning with Terraform is supported for most Harness integrations. The steps required for each integration are covered in their documentation.
- Provision a Kubernetes namespace and deploy your application to it in a single pipeline.
- Create ephemeral infrastructure per pull request, deploy to it, and tear it down afterward.
- Provision cloud infrastructure and deploy your application in one automated flow.

Go to [Provision infrastructure dynamically with Terraform](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/terraform-infra/provision-infra-dynamically-with-terraform.md) to configure dynamic provisioning.

**AWS OIDC connector support**

Terraform provisioning supports AWS connectors with OIDC authentication, but it requires Delegate version `854xx` or later. Go to to configure OIDC authentication.

**Limitations**: infrastructure provisioning is limited to what is available in the target environment. For example, the cloud-agnostic Kubernetes infrastructure requires that you have an existing cluster, so you cannot provision a new cluster. But it does let you provision a namespace. The Google Kubernetes Engine infrastructure option lets you provision a cluster and namespace.
* * *

## Terraform stepsDirect link to heading(terraform-steps)

Harness provides the following Terraform steps for your CD pipelines:
- **Terraform Plan**: Previews infrastructure changes before applying them. Go to [Plan Terraform provisioning with the Terraform Plan step](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/terraform-infra/run-a-terraform-plan-with-the-terraform-plan-step.md) to configure the Plan step.
- **Terraform Apply**: Creates or updates infrastructure based on Terraform configuration files. Go to [Provision with the Terraform Apply step](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/terraform-infra/run-a-terraform-plan-with-the-terraform-apply-step.md) to configure the Apply step.
- **Terraform Destroy**: Removes provisioned infrastructure. Go to [Remove infrastructure with the Terraform Destroy step](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/terraform-infra/remove-provisioned-infra-with-terraform-destroy.md) to configure the Destroy step.
- **Terraform Rollback**: Reverts to a previous Terraform state. Go to [Rollback infrastructure with the Terraform Rollback step](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/terraform-infra/rollback-provisioned-infra-with-the-terraform-rollback-step.md) to configure the Rollback step.
* * *

## Install Terraform on delegatesDirect link to heading(install-terraform-on-delegates)

Terraform must be installed on the delegate to use local Terraform configuration files in Harness Terraform steps.

You can install Terraform manually or use the `INIT_SCRIPT` environment variable in the Delegate YAML.

Go to [Build custom delegate images with third-party tools](../../../../harness-platform/use-harness-platform/delegates/delegate/install-delegates/build-custom-delegate-images-with-third-party-tools.md) to install Terraform on a delegate.

The Harness Delegate uses RedHat Universal Base Image \(redhat/ubi8\). The following example script installs Terraform 1.9.8, the stable release as of January 2026:
* * *

## Terraform Cloud and EnterpriseDirect link to heading(terraform-cloud-and-enterprise)

In addition to running Terraform configuration files locally on the Harness Delegate, Harness supports running Terraform Cloud and Enterprise workspaces.

There are two ways you can run Terraform Cloud and Enterprise workspaces:
- **API-driven workflow**: Use Terraform Cloud or Enterprise as a backend for state management while running Terraform commands on the Harness Delegate. This approach uses standard Terraform steps \(Plan, Apply, Destroy, Rollback\) and stores state in Terraform Cloud or Enterprise. The delegate runs the Terraform commands and communicates with Terraform Cloud or Enterprise to store and retrieve state.
- **VCS-driven workflow**: Trigger Terraform Cloud or Enterprise workspace runs directly from Harness. This approach uses the Terraform Cloud Run step to trigger runs in your Terraform Cloud or Enterprise workspaces. The workspace is connected to a VCS repository, and Terraform Cloud or Enterprise runs the Terraform commands.

Harness provides dedicated steps for Terraform Cloud and Enterprise workflows:
- **Terraform Cloud Run**: Triggers a run in your Terraform Cloud or Enterprise workspace and monitors the run status.
- **Terraform Cloud Rollback**: Rolls back to a previous run state in your Terraform Cloud or Enterprise workspace.

Go to [Terraform Cloud deployments](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/terraform-infra/terraform-cloud-deployments.md) to integrate with Terraform Cloud and Enterprise workspaces.
* * *

## Terraform logsDirect link to heading(terraform-logs)

All logs produced by Terraform are printed in Harness step execution logs. Logs from `stdout` are printed as they are, and logs from `stderr` are printed in red.
* * *

## Next stepsDirect link to heading(next-steps)

Explore these related topics for more details on Terraform provisioning in Harness.
- [Provision infrastructure dynamically with Terraform](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/terraform-infra/provision-infra-dynamically-with-terraform.md): Provision target deployment infrastructure in pipeline stages.
- [Terraform Cloud deployments](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/terraform-infra/terraform-cloud-deployments.md): Integrate with Terraform Cloud and Enterprise workspaces.
- [Provisioning overview](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/provisioning-overview.md): Understand other provisioning options available in Harness.

| [Previous Terraform](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/terraform-infra.md) | [Next Provision Infrastructure Dynamically](../../../../continuous-delivery/use-continuous-delivery/provision-infrastructure/terraform-infra/provision-infra-dynamically-with-terraform.md) |

Last updated 4 days ago

Was this helpful?
```
#!/bin/bash