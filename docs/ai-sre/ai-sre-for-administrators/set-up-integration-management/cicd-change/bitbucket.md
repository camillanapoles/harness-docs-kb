---
title: "bitbucket"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/bitbucket.md
depth: 4
in_degree: 2
out_degree: 7
images_b64: 0
---
### How AI SRE supports BitbucketDirect link to heading(how-ai-sre-supports-bitbucket)

AI SRE treats Bitbucket as a change source for the [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md). It polls Bitbucket Cloud for pull request activity and ingests merged pull requests as code changes, which are then correlated with incidents during investigation.
- **Pull request ingestion:** AI SRE polls Bitbucket Cloud on a schedule and records pull request events as changes.
- **Bitbucket Cloud only:** Pull request ingestion is supported for Bitbucket Cloud, not Bitbucket Data Center or Server.

### Set up BitbucketDirect link to heading(set-up-bitbucket)

Connect Bitbucket Cloud through its change source:
- Go to [Bitbucket change source](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/bitbucket.md) to connect Bitbucket Cloud and configure pull request polling.

### Related conceptsDirect link to heading(related-concepts)
- Go to [GitHub Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/github.md) to ingest pull requests and send build and deploy webhooks.
- Go to [Harness Code Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/harness-code.md) to ingest pull requests with no connector required.
- Go to [Integration Management](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to review all AI SRE integrations.

| [Previous CI/CD and Change Sources](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change.md) | [Next CircleCI](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/circleci.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Bitbucket is a Git-based source control platform for hosting repositories and managing pull requests.