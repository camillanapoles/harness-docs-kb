---
title: "circleci"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/circleci.md
depth: 4
in_degree: 4
out_degree: 7
images_b64: 0
---
### How AI SRE supports CircleCIDirect link to heading(how-ai-sre-supports-circleci)

AI SRE treats CircleCI as a change source for the [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md). CircleCI workflows POST build and deploy webhooks to an AI SRE endpoint, which records them as changes for correlation with incidents.
- **Build and deploy webhooks:** CircleCI workflows send build and deploy events to AI SRE over HTTP.
- **Change correlation:** AI SRE correlates the ingested builds and deployments with active incidents during investigation.

### Set up CircleCIDirect link to heading(set-up-circleci)

Configure CircleCI as a change source with the following steps:
- Go to [CircleCI change source](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/circleci.md) to configure the build and deploy webhooks from your CircleCI workflows.

### Next stepsDirect link to heading(next-steps)
- Go to [Jenkins Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/jenkins.md) to send build and deploy webhooks from Jenkins pipelines.
- Go to [Travis CI Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/travis-ci.md) to send build and deploy webhooks from Travis CI.
- Go to [Integration Management](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to review all AI SRE integrations.

| [Previous Bitbucket](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/bitbucket.md) | [Next GitHub](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/github.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CircleCI is a continuous integration and delivery platform that runs build, test, and deploy workflows.