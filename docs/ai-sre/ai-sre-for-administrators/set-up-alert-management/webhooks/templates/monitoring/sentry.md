---
title: "sentry"
path: /ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/sentry.md
depth: 6
in_degree: 4
out_degree: 2
images_b64: 0
---
### OverviewDirect link to heading(overview)

Sentry provides:
- **Error tracking:** Capture and track application errors
- **Performance monitoring:** Monitor application performance issues
- **Release tracking:** Link errors to specific releases
- **User context:** Track which users are affected
- **Stack traces:** Detailed error context and debugging information
* * *

### Set up Sentry integrationDirect link to heading(set-up-sentry-integration)

Complete the following steps to connect Sentry to Harness AI SRE:
1. Navigate to **Integrations** in the main menu.
2. Click **New Integration**.
3. Select **Sentry** from the template options.
4. Enter a name and generate an ID.
5. Copy the generated webhook URL.
6. In your Sentry project settings, configure a webhook integration pointing to the copied URL.
7. Configure payload mapping to match Sentry issue fields to Harness AI SRE fields.
8. Set up route alerts to route and filter incoming Sentry issues.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Route Alerts](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/alert-rules/overview.md) to route Sentry alerts.
- Go to [Ingest Alerts Overview](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/overview.md) to view other integrations.

| [Previous Prometheus AlertManager Webhook Template](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/monitoring/prometheus.md) | [Next CI/CD and Development](../../../../../../ai-sre/ai-sre-for-administrators/set-up-alert-management/webhooks/templates/cicd.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Configure Sentry integration to receive error tracking and performance monitoring alerts in Harness AI SRE.