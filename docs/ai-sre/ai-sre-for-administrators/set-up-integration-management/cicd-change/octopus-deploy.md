---
title: "octopus-deploy"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/octopus-deploy.md
depth: 4
in_degree: 2
out_degree: 5
images_b64: 0
---
### How AI SRE supports Octopus DeployDirect link to heading(how-ai-sre-supports-octopus-deploy)

AI SRE treats Octopus Deploy as a change source for the [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md). Octopus Deploy POSTs deployment webhooks to an AI SRE endpoint, and AI SRE records them as changes for correlation with incidents.
- **Deployment webhooks:** Octopus Deploy sends deployment events to AI SRE over HTTP.
- **Change correlation:** AI SRE correlates the ingested deployments with active incidents during investigation.

### Set up Octopus DeployDirect link to heading(set-up-octopus-deploy)

Configure Octopus Deploy as a change source with the following step:
- Go to [Octopus Deploy webhook template](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd/octopus-deploy.md) to configure the deployment webhooks from Octopus Deploy.

### Next stepsDirect link to heading(next-steps)
- Go to [Jenkins Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/jenkins.md) to send build and deploy webhooks from Jenkins pipelines.
- Go to [Terraform Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/terraform.md) to send Terraform apply events as deployment data.
- Go to [Integration Management](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to review all AI SRE integrations.

| [Previous Jenkins](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/jenkins.md) | [Next Terraform](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/terraform.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Octopus Deploy is a deployment automation and release management platform for shipping software to multiple environments.