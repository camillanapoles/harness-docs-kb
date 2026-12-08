---
title: "harness-pipelines"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/harness-pipelines.md
depth: 4
in_degree: 3
out_degree: 6
images_b64: 0
---
### How AI SRE supports Harness PipelinesDirect link to heading(how-ai-sre-supports-harness-pipelines)

AI SRE supports Harness Pipelines through two mechanisms. Pipelines send build and deploy data natively as a change source, and runbooks trigger pipelines as an automated response action.
- **Build and deploy data:** Harness Pipelines send build and deploy events to the [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md) as native change data.
- **Runbook actions:** Runbooks trigger Harness Pipelines to automate remediation and response steps during incidents.

### Set up Harness PipelinesDirect link to heading(set-up-harness-pipelines)

Configure Harness Pipelines as a change source and runbook action with the following steps:
- Go to [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md) to configure build and deploy data from Harness Pipelines.
- Go to [Harness Pipelines runbook action](../../../../ai-sre/ai-sre-for-administrators/set-up-runbook-management/integrations/source-control/harness-pipelines.md) to trigger pipelines from runbooks.

### Next stepsDirect link to heading(next-steps)
- Go to [Harness Code Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/harness-code.md) to ingest pull requests with no connector required.
- Go to [GitHub Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/github.md) to ingest pull requests and send build and deploy webhooks.
- Go to [Integration Management](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to review all AI SRE integrations.

| [Previous Harness Code](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/harness-code.md) | [Next Jenkins](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/jenkins.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Pipelines are the CI/CD pipelines built into the Harness Platform for building, testing, and deploying applications.