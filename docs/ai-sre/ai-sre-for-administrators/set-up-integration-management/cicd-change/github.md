---
title: "github"
path: /ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/github.md
depth: 4
in_degree: 5
out_degree: 8
images_b64: 0
---
### How AI SRE supports GitHubDirect link to heading(how-ai-sre-supports-github)

AI SRE supports GitHub through two mechanisms. It ingests pull requests as a change source and receives alert webhooks that create or update incidents.
- **Pull request ingestion:** AI SRE polls GitHub for pull request activity and records merged pull requests as changes for the [Deploy Change Investigator](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/deploy-change-investigator.md).
- **Build and deploy webhooks:** GitHub Actions workflows POST build and deploy events to AI SRE as change data.
- **Alert webhooks:** GitHub POSTs alerts to an AI SRE webhook URL, which creates or updates incidents.

### Set up GitHubDirect link to heading(set-up-github)

Configure GitHub as a change source and alert webhook with the following steps:
- Go to [GitHub change source](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/github.md) to configure pull request ingestion.
- Go to [GitHub Actions change source](../../../../ai-sre/ai-sre-for-administrators/set-up-change-management/sources/github-actions.md) to send build and deploy webhooks from GitHub Actions workflows.
- Go to [GitHub alert webhook](../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/integration-guides/cicd/github.md) to forward GitHub alerts as incidents.

### Next stepsDirect link to heading(next-steps)
- Go to [GitLab Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/gitlab.md) to send build and deploy webhooks and forward alerts.
- Go to [Bitbucket Integration](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/bitbucket.md) to ingest pull requests from Bitbucket Cloud.
- Go to [Integration Management](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/index.md) to review all AI SRE integrations.

| [Previous CircleCI](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/circleci.md) | [Next GitLab](../../../../ai-sre/ai-sre-for-administrators/set-up-integration-management/cicd-change/gitlab.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

GitHub is a Git-based source control and automation platform for hosting repositories, managing pull requests, and running GitHub Actions workflows.