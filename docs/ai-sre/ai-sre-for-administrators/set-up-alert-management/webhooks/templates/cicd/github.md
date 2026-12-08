---
title: "github"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd/github.md
depth: 6
in_degree: 4
out_degree: 2
images_b64: 0
---
### OverviewDirect link to heading(overview)

GitHub provides:
- **Repository events:** Push, pull request, and release notifications
- **Deployment events:** Track deployment status and outcomes
- **Issue tracking:** Monitor issue creation and updates
- **Security alerts:** Receive Dependabot and security scanning alerts
- **Workflow events:** GitHub Actions workflow status
* * *

### Set up GitHub integrationDirect link to heading(set-up-github-integration)

Complete these steps to connect GitHub to Harness AI SRE:
1. Navigate to **Integrations** in the main menu.
2. Click **New Integration**.
3. Select **GitHub** from the template options.
4. Enter a name and generate an ID.
5. Copy the generated webhook URL.
6. In your GitHub repository settings, add a webhook pointing to the copied URL.
7. Configure payload mapping to match GitHub event fields to Harness AI SRE fields.
8. Set up route alerts to route and filter incoming GitHub events.
* * *

### Next stepsDirect link to heading(next-steps)
- [Route alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md): Route GitHub alerts to the right destinations.
- [Ingest alerts overview](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md): View other integrations.

| [Previous Bitbucket Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd/bitbucket.md) | [Next GitLab Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd/gitlab.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure GitHub integration to receive repository event notifications in Harness AI SRE.