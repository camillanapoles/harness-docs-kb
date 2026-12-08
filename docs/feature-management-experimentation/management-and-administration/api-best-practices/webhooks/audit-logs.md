---
title: "audit-logs"
path: /feature-management-experimentation/management-and-administration/api-best-practices/webhooks/audit-logs.md
depth: 4
in_degree: 4
out_degree: 4
images_b64: 0
---
## OverviewDirect link to heading(overview)

Use this outgoing webhook to integrate FME changes into the tools that your team already uses. You can use FME webhooks to enhance your monitoring, tracking, and analytics tools by updating external issue trackers and support tickets or overlaying performance charts.

Anytime a feature flag is modified, we send an HTTP POST payload to the webhook's configured URL. The data sent has the following schema. Any response code other than 200 is marked as failure.

```html
{
 "name": "string", // name of the feature.
 "type": "string", // 'split' for now.
 "changeNumber": 1234, // version of the feature definition post change.
 "time": 5678, // the unix timestamp of the change.
 "definition": "string", // the definition of this feature post change.
 "description": "string", // a readable summary of the change.
 "link": "string", // a link to the Split. Nullable.
 "environmentName": "string", // name of the environment in which this Split was changed.
 "editor": "string", // who made this change.
 "schemaVersion": 1, // version of schema for this doc.
 "previous": <a reference to a similar object representing the previous change>
}
```
## RetryDirect link to heading(retry)

If Harness FME receives a non-200 response to a webhook POST, Harness FME waits 300 milliseconds and attempts to retry the delivery once.

## Configure the webhookDirect link to heading(configure-the-webhook)

To configure this webhook:
1. Click the **user's initials** at the bottom of the left navigation pane and click **Admin settings**.
2. Click **Integrations** and navigate to the **Marketplace** tab.
3. Find Outgoing webhook \(Audit log\), click **Add** and select the Harness FME project for which you would like to configure the integration.
4. Check the environments where you want data sent from.
5. Enter the URL where the POST should be sent.
6. Click **Save**.

If you experience any issues with webhook delivery or payload configuration, contact [Harness Support](../../../../feature-management-experimentation/troubleshooting-and-resources/fme-support.md).

## Next stepsDirect link to heading(next-steps)
- Go to [Environment-level Audit Logs](../../../../feature-management-experimentation/management-and-administration/audit-logs/environment.md) to view environment-level audit logs in the user interface.
- Go to [Webhook for admin audit logs](../../../../feature-management-experimentation/management-and-administration/api-best-practices/webhooks/admin-audit-logs.md) to send admin audit log events to a webhook.

| [Previous Webhooks](../../../../feature-management-experimentation/management-and-administration/api-best-practices/webhooks.md) | [Next Admin Audit Logs](../../../../feature-management-experimentation/management-and-administration/api-best-practices/webhooks/admin-audit-logs.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.