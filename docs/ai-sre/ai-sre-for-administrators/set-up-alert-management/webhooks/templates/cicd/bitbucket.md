---
title: "bitbucket"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd/bitbucket.md
depth: 6
in_degree: 2
out_degree: 2
images_b64: 0
---
### OverviewDirect link to heading(overview)

Bitbucket provides:
- **Repository events:** Push, pull request, and branch notifications.
- **Pipeline events:** Bitbucket Pipelines status and failures.
- **Deployment events:** Track deployment status.
- **Code review:** Monitor pull request activity.
- **Build status:** Receive build success and failure notifications.
* * *

### Set up Bitbucket integrationDirect link to heading(set-up-bitbucket-integration)

Complete these steps to connect Bitbucket to Harness AI SRE:
1. Navigate to **Integrations** in the main menu.
2. Click **New Integration**.
3. Select **Bitbucket** from the template options.
4. Enter a name and generate an ID.
5. Copy the generated webhook URL.
6. In your Bitbucket repository settings, add a webhook pointing to the copied URL.
7. Configure payload mapping to match Bitbucket event fields to Harness AI SRE fields.
8. Set up route alerts to route and filter incoming Bitbucket events.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Route Alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md) to route Bitbucket alerts.
- Go to [Ingest Alerts Overview](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md) to view other integrations.

| [Previous CI/CD and Development](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd.md) | [Next GitHub Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd/github.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure Bitbucket integration to receive repository event notifications in Harness AI SRE.