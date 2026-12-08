---
title: "harness-code"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/harness-code.md
depth: 4
in_degree: 3
out_degree: 6
images_b64: 0
---
### How AI SRE supports Harness CodeDirect link to heading(how-ai-sre-supports-harness-code)

AI SRE treats Harness Code as a change source for the [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md). Because Harness Code is native to the Harness Platform, AI SRE ingests pull requests automatically without an external connector.
- **Pull request ingestion:** AI SRE records Harness Code pull requests as changes for correlation with incidents.
- **No connector required:** The integration is internal to the Harness Platform, so no external credentials or connector setup is needed.

### Set up Harness CodeDirect link to heading(set-up-harness-code)

Configure Harness Code as a change source with the following step:
- Go to [Harness Code change source](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/harness-code.md) to enable pull request ingestion from Harness Code repositories.

### Next stepsDirect link to heading(next-steps)
- Go to [GitHub Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/github.md) to ingest pull requests from GitHub.
- Go to [Harness Pipelines Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/harness-pipelines.md) to send build and deploy data and trigger pipelines from runbooks.
- Go to [Integration Management](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to review all AI SRE integrations.

| [Previous GitLab](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/gitlab.md) | [Next Harness Pipelines](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/harness-pipelines.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Code is the Git-based source control module built into the Harness Platform for hosting repositories and managing pull requests.