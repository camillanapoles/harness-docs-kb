---
title: "terraform"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/terraform.md
depth: 4
in_degree: 2
out_degree: 6
images_b64: 0
---
### How AI SRE supports TerraformDirect link to heading(how-ai-sre-supports-terraform)

AI SRE treats Terraform as a change source for the [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md). Terraform sends apply events to an AI SRE endpoint as deployment data, and AI SRE records them as changes for correlation with incidents.
- **Apply events as deployment data:** Terraform apply events are ingested as deployments.
- **Change correlation:** AI SRE correlates the ingested apply events with active incidents during investigation.

### Set up TerraformDirect link to heading(set-up-terraform)

Configure Terraform as a change source with the following step:
- Go to [Terraform change source](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/terraform.md) to configure Terraform apply events as deployment data.

### Next stepsDirect link to heading(next-steps)
- Go to [Octopus Deploy Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/octopus-deploy.md) to send deployment webhooks from Octopus Deploy.
- Go to [Harness Pipelines Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/harness-pipelines.md) to send build and deploy data and trigger pipelines from runbooks.
- Go to [Integration Management](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to review all AI SRE integrations.

| [Previous Octopus Deploy](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/octopus-deploy.md) | [Next Travis CI](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/travis-ci.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Terraform is an infrastructure-as-code tool for provisioning and managing infrastructure through declarative configuration.