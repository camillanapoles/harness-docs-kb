---
title: "travis-ci"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd/travis-ci.md
depth: 6
in_degree: 4
out_degree: 2
images_b64: 0
---
### OverviewDirect link to heading(overview)

Travis CI provides:
- **Build notifications:** Track build success and failures.
- **Deployment events:** Monitor deployment status.
- **Test results:** Receive test failure notifications.
- **Branch builds:** Track builds across branches.
- **Pull request builds:** Monitor PR build status.
* * *

### Set up Travis CI integrationDirect link to heading(set-up-travis-ci-integration)

To connect Travis CI to Harness AI SRE, complete these steps:
1. Navigate to **Integrations** in the main menu.
2. Click **New Integration**.
3. Select **Travis CI** from the template options.
4. Enter a name and generate an ID.
5. Copy the generated webhook URL.
6. In your Travis CI repository settings, configure a webhook notification pointing to the copied URL.
7. Configure payload mapping to match Travis CI event fields to Harness AI SRE fields.
8. Set up route alerts to route and filter incoming Travis CI events.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Route Alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md) to route Travis CI alerts.
- Go to [Ingest Alerts Overview](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md) to view other integrations.

| [Previous Octopus Deploy Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd/octopus-deploy.md) | [Next Cloud Platforms](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cloud.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure Travis CI integration to receive build and deployment notifications in Harness AI SRE.