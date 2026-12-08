---
title: "terraform-module-operationalization"
path: /continuous-delivery/troubleshooting-and-resources/resources/new-user/terraform-module-operationalization.md
depth: 4
in_degree: 3
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to
- How to around the provider with source control, automated plan and apply steps, state management, and monitoring
- Understand the for Terraform module development

## Before you beginDirect link to heading(before-you-begin)

Make sure you have the following:
1. Basic understanding of Terraform and its concepts.
2. A Harness account.
3. Terraform installed on the local machine.

## Onboarding stepsDirect link to heading(onboarding-steps)

### Install and set up the Harness Terraform ProviderDirect link to heading(install-and-set-up-the-harness-terraform-provider)

Use the following resources to install and configure the provider:
- [Terraform Registry](https://registry.terraform.io/providers/harness/harness).
- For more information, see the following docs:
 - [Onboard with Terraform Provider](../../../../harness-platform/troubleshooting-and-resources/tutorials/onboard-terraform-provider.md)
 - [Harness Terraform Provider overview](../../../../harness-platform/use-harness-platform/automation/terraform-provider/harness-terraform-provider-overview.md)
 - [Advanced Terraform onboarding](../../../../harness-platform/use-harness-platform/automation/terraform-provider/advanced-terraform-onboarding.md)

### Automation build practicesDirect link to heading(building-automation)

Follow these practices to build automation with the provider:
- **Source control**: Save Terraform configurations in a version control system like Git. This helps in tracking changes and enables collaboration.
- **Automate Plan and Apply**: Implement CI/CD tools to automate the `terraform plan` and `terraform apply` steps. Popular choices include using Harness CD pipelines to automate and onboard services.

An automation pipeline in Harness can be built as follows:
1. **State Management**: Use remote state storage solutions, such as Terraform Cloud or AWS S3 with state locking, to ensure that state is consistent across various environments or teams.
2. **Notifications**: Implement notifications for Terraform actions. If something goes wrong during `terraform apply`, it can be beneficial to have notifications sent to Slack, email, etc.
3. **Monitoring and Logging**: Monitor infrastructure with tools like Grafana or Prometheus. Logging changes and activities help in audit trails.
4. **Secrets Management**: Use tools like HashiCorp Vault or AWS Secrets Manager to securely store sensitive information like API keys.
5. **Backup**: Regularly back up Terraform state files to prevent data loss.
6. **Documentation**: Maintain a well documented record of all Terraform scripts and modules. Documenting the design decisions and usage instructions ensures that any team member can understand and use the automation built around the Terraform provider.

## Sample architectureDirect link to heading(sample-architecture)

Harness maintains a collection of Terraform resources centered around the implementation of Harness resources to support Terraform Module development.

For more information, go to [Harness Terraform Module Development Solution](https://github.com/harness-community/solutions-architecture/tree/main/terraform-development-factory).

## Next stepsDirect link to heading(next-steps)
- Go to the [Terraform Registry](https://registry.terraform.io/providers/harness/harness) to review provider resources and data sources.
- Go to [Harness Terraform Provider overview](../../../../harness-platform/use-harness-platform/automation/terraform-provider/harness-terraform-provider-overview.md) to learn how the provider fits into platform automation.
- Go to [Advanced Terraform onboarding](../../../../harness-platform/use-harness-platform/automation/terraform-provider/advanced-terraform-onboarding.md) to extend the automation built in this topic.

By integrating the Harness Terraform Provider into workflows, teams can achieve a high degree of automation and repeatability in deploying and managing resources on Harness. Follow best practices for Terraform and CI/CD to get the best results.

| [Previous 15. Deployment Automation with the Terraform Provider](../../../../continuous-delivery/troubleshooting-and-resources/resources/new-user/rampup-terraform-provider.md) | [Next Back up Harness deployments in Git using Git Experience and Terraform](../../../../continuous-delivery/troubleshooting-and-resources/resources/new-user/backup-harness-in-git.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness is a Continuous Delivery as a Service platform and Terraform is an open source Infrastructure as Code tool. Integrating them allows you to manage Harness resources with Terraform, enabling automation and version control for your deployment infrastructure.

This topic provides steps to onboard and use the Harness Terraform Provider and instructions on how to use it to build automation.