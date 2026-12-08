---
title: "jenkins"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/jenkins.md
depth: 4
in_degree: 5
out_degree: 7
images_b64: 0
---
### How AI SRE supports JenkinsDirect link to heading(how-ai-sre-supports-jenkins)

AI SRE treats Jenkins as a change source for the [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md). Jenkins pipelines POST build and deploy webhooks to an AI SRE endpoint using shell scripts, and AI SRE records them as changes for correlation with incidents.
- **Build and deploy webhooks:** Jenkins pipelines send build and deploy events to AI SRE through shell scripts.
- **Change correlation:** AI SRE correlates the ingested builds and deployments with active incidents during investigation.

### Set up JenkinsDirect link to heading(set-up-jenkins)

Configure Jenkins as a change source with the following step:
- Go to [Jenkins change source](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/jenkins.md) to configure the build and deploy webhooks from your Jenkins pipelines.

### Next stepsDirect link to heading(next-steps)
- Go to [CircleCI Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/circleci.md) to send build and deploy webhooks from CircleCI workflows.
- Go to [GitLab Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/gitlab.md) to send build and deploy webhooks from GitLab CI.
- Go to [Integration Management](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to review all AI SRE integrations.

| [Previous Harness Pipelines](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/harness-pipelines.md) | [Next Octopus Deploy](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/octopus-deploy.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Jenkins is an open-source automation server for building, testing, and deploying software through pipelines.