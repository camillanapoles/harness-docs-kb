---
title: "gitlab"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd/gitlab.md
depth: 6
in_degree: 4
out_degree: 2
images_b64: 0
---
### OverviewDirect link to heading(overview)

GitLab provides:
- **Repository events:** Push, merge request, and tag notifications
- **Pipeline events:** CI/CD pipeline status and failures
- **Deployment events:** Track deployment outcomes
- **Issue tracking:** Monitor issue and merge request activity
- **Security scanning:** Receive security vulnerability alerts
* * *

### Set up GitLab integrationDirect link to heading(set-up-gitlab-integration)

Complete these steps to connect GitLab to Harness AI SRE:
1. Navigate to **Integrations** in the main menu.
2. Click **New Integration**.
3. Select **GitLab** from the template options.
4. Enter a name and generate an ID.
5. Copy the generated webhook URL.
6. In your GitLab project settings, add a webhook pointing to the copied URL.
7. Configure payload mapping to match GitLab event fields to Harness AI SRE fields.
8. Set up route alerts to route and filter incoming GitLab events.
* * *

### Next stepsDirect link to heading(next-steps)
- [Route alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md): Route GitLab alerts to the right destinations.
- [Ingest alerts overview](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md): View other integrations.

| [Previous GitHub Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd/github.md) | [Next Octopus Deploy Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd/octopus-deploy.md) |

Last updated 7 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure GitLab integration to receive repository and pipeline event notifications in Harness AI SRE.