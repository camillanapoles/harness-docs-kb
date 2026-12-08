---
title: "admin-audit-logs"
path: /feature-management-experimentation/management-and-administration/api-best-practices/webhooks/admin-audit-logs.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
## OverviewDirect link to heading(overview)

Use this outgoing webhook to integrate admin changes into the tools that your team already uses. You can use admin webhooks to make sure you have all the changes that have been made to your team's base config logged within your systems for audit purposes.

Anytime a Harness FME project, environment, API key, traffic type, user, group, security setting, general setting, experiment setting, or integration is modified, we send an HTTP POST payload to the webhook's configured URL. The data sent has the following schema. Any response code other than 200 is marked as failure.

Note: In the following JSON example, any indicates that a value could be a string, boolean, number, object, array, or null.

```typescript
{
 "id": string,       // The ID of the change
 "type": "audit_log",    // The type of this object (always the same)
 "auditLogType": string,  // The object type, '.', change type (e.g. "security_settings.updated")
 "editor": {        // The entity that made the change
  "id": string       //  ID of the entity
  "name": string      //  The name of the entity
  "type": string      //  The type of the entity (e.g. "user")
 },
 "createdAt": int64,    // The millisecond that the change was recorded
 "currentObject": null | { // The current form of the object that changed or null if deleted
  [propName: string]: any //  Properties of the object
 },
 "changes": {        // The properties of the object that changed
  [propName: string]: {  //  A property of the object that changed (only top level props)
   "from": any,      //  The "before" value, or null if this was a "created" change
   "to": any       //  The "after" value, of null if this was a "deleted" change
  }
 }
}
```
## RetryDirect link to heading(retry)

If Harness FME receives a non-200 response to a webhook POST, Harness FME waits 300 milliseconds and attempts to retry the delivery once.

## Configure the webhookDirect link to heading(configure-the-webhook)

To configure this webhook, do the following:
1. Click the user's initials at the bottom of the left navigation pane and click Admin settings.
2. Click Integrations and navigate to the Marketplace tab.
3. Find Outgoing webhook \(Admin audit logs\), click Add and select the Harness FME project for which you would like to configure the integration.
4. Enter the URL where the POST should be sent.
5. Click Save.

If you experience any issues with webhook delivery or payload configuration, contact [Harness Support](../../../../feature-management-experimentation/troubleshooting-and-resources/fme-support.md).

## Next stepsDirect link to heading(next-steps)
- Go to [Admin Audit Logs](../../../../feature-management-experimentation/management-and-administration/audit-logs/admin.md) to view admin audit log changes in the user interface.
- Go to [Webhook for audit logs](../../../../feature-management-experimentation/management-and-administration/api-best-practices/webhooks/audit-logs.md) to send feature flag audit log events to a webhook.

| [Previous Audit Logs](../../../../feature-management-experimentation/management-and-administration/api-best-practices/webhooks/audit-logs.md) | [Next Impressions](../../../../feature-management-experimentation/management-and-administration/api-best-practices/webhooks/impressions.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.