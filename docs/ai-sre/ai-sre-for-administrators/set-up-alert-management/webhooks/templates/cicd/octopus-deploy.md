---
title: "octopus-deploy"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd/octopus-deploy.md
depth: 6
in_degree: 4
out_degree: 2
images_b64: 0
---
### OverviewDirect link to heading(overview)

Octopus Deploy provides:
- **Deployment events:** Track deployment success and failures.
- **Release notifications:** Monitor release progression.
- **Environment deployments:** Track deployments across environments.
- **Runbook automation:** Receive runbook execution status.
- **Infrastructure events:** Monitor deployment target health.
* * *

### Set up Octopus Deploy integrationDirect link to heading(set-up-octopus-deploy-integration)

Complete these steps to connect Octopus Deploy to Harness AI SRE:
1. Navigate to **Integrations** in the main menu.
2. Click **New Integration**.
3. Select **Octopus Deploy** from the template options.
4. Enter a name and generate an ID.
5. Copy the generated webhook URL.
6. In your Octopus Deploy instance, configure a subscription webhook pointing to the copied URL.
7. Configure payload mapping to match Octopus Deploy event fields to Harness AI SRE fields.
8. Set up route alerts to route and filter incoming Octopus Deploy events.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Route Alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md) to route Octopus Deploy alerts.
- Go to [Ingest Alerts Overview](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md) to view other integrations.

| [Previous GitLab Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd/gitlab.md) | [Next Travis CI Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd/travis-ci.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure Octopus Deploy integration to receive deployment event notifications in Harness AI SRE.