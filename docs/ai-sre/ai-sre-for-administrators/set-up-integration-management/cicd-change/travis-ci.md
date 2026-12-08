---
title: "travis-ci"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/travis-ci.md
depth: 4
in_degree: 2
out_degree: 7
images_b64: 0
---
### How AI SRE supports Travis CIDirect link to heading(how-ai-sre-supports-travis-ci)

AI SRE treats Travis CI as a change source for the [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md). Travis CI POSTs build and deploy webhooks to an AI SRE endpoint, and AI SRE records them as changes for correlation with incidents.
- **Build and deploy webhooks:** Travis CI sends build and deploy events to AI SRE over HTTP.
- **Change correlation:** AI SRE correlates the ingested builds and deployments with active incidents during investigation.

### Set up Travis CIDirect link to heading(set-up-travis-ci)

Configure Travis CI as a change source with the following step:
- Go to [Travis CI webhook template](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd/travis-ci.md) to configure the build and deploy webhooks from Travis CI.

### Next stepsDirect link to heading(next-steps)
- Go to [CircleCI Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/circleci.md) to send build and deploy webhooks from CircleCI workflows.
- Go to [Jenkins Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/jenkins.md) to send build and deploy webhooks from Jenkins pipelines.
- Go to [Integration Management](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to review all AI SRE integrations.

| [Previous Terraform](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/terraform.md) | [Next Ticketing and ITSM](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/ticketing-itsm.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Travis CI is a hosted continuous integration service for building, testing, and deploying projects.