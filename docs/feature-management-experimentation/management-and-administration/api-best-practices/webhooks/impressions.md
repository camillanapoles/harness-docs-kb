---
title: "impressions"
path: /feature-management-experimentation/management-and-administration/api-best-practices/webhooks/impressions.md
depth: 4
in_degree: 4
out_degree: 5
images_b64: 0
---
## Outgoing dataDirect link to heading(outgoing-data)

When an impression is recorded by an SDK, Harness FME sends an HTTP `POST` payload to the configured webhook URL in JSON format \(`Content-Type: application/json`\). Impressions are batched and delivered approximately every 10 seconds. To reduce latency, each request is gzipped unless the endpoint is a Slack or [Fivetran](https://fivetran.com/) webhook.

```
[
 {
  "key": "string", // A primary key used for both targeting (matching in rules or segments) and bucketing (treatment assignment), unless a separate bucketingKey was explicitly provided at the time of evaluation.
  "split": "string", // feature flag name
  "environmentId": "string", // environment id where we are evaluating the feature flag
  "environmentName": "string", // environment name
  "treatment": "string", // treatment we gave to this key
  "time": "long", // timestamp when the SDK made the evaluation
  "bucketingKey": "string", // Optional, a key used for hashing to determine the treatment bucket when provided. If not provided, defaults to the matching key.
  "label": "string", // the rule that was applied to return a treatment
  "machineName": "string", // the hostname of the SDK host (if available)
  "machineIp": "string", // the IP of the SDK host (if available)
  "splitVersionNumber": "long", // equivalent to the generation time
  "sdk": "string", // the SDK language that evaluated the feature flag
  "sdkVersion": "string", // the SDK version that evaluated the feature flag
  "properties": "string" // reserved for future use
 },
 // ... a list of objects with the same type
]
```
A `200` response indicates successful delivery. Any other response code is marked as a failure.

## RetryDirect link to heading(retry)

If Harness FME receives a non-`200` response from your endpoint, it waits 300 milliseconds and retries delivery once. For sustained failures, go to below.

## Delivery protectionDirect link to heading(delivery-protection)

To ensure reliable delivery, Harness monitors the health of each configured webhook endpoint. If an endpoint returns a sustained high rate of errors \(non-2xx responses, timeouts, or connection failures\), delivery to that specific integration configuration may be temporarily paused.

This protection is applied per integration configuration. Other integrations or configurations within the same project are not affected.

### What happens during a pauseDirect link to heading(what-happens-during-a-pause)

When delivery is paused, the following occurs:
- After a short cooldown period, Harness automatically retries delivery.
- If the endpoint has recovered and responds successfully, normal delivery resumes immediately.
- If the endpoint continues to fail, the pause is extended.

### What does not trigger a pauseDirect link to heading(what-does-not-trigger-a-pause)

Occasional or sporadic errors do not cause a pause. Only a sustained pattern of failures activates this protection.

### Recommended actionsDirect link to heading(recommended-actions)

If you notice a gap in impression delivery:
1. **Check your endpoint health**: Verify that your receiving service is reachable, responding with 2xx status codes, and processing requests promptly.
2. **Review error responses**: If your endpoint is returning 4xx or 5xx errors, identify and fix the root cause. Once your endpoint responds successfully, delivery resumes automatically.

## SetupDirect link to heading(setup)

To configure the impressions webhook:
1. From the Harness FME navigation menu, click **FME Settings** > **Integrations** and select **Webhooks** from the categories menu.
2. Click **Add** on the **Outgoing Webhook \(Impressions\)** integration and select a project to add the webhook to.
3. Select one or more environments from which impressions should be sent.
4. Enter the webhook URL where `POST` requests should be sent.
5. Click **Save**.

If you experience any issues with webhook delivery or payload configuration, contact [Harness Support](../../../../feature-management-experimentation/troubleshooting-and-resources/fme-support.md).

## Next stepsDirect link to heading(next-steps)
- Go to [Consuming Split Impressions Webhooks with a Django App Server](../../../../feature-management-experimentation/management-and-administration/integrations/guides/consume-impressions.md) to consume impression webhooks with a Django app server.
- Go to [Webhook for metric alerts](../../../../feature-management-experimentation/management-and-administration/api-best-practices/webhooks/metric-alerts.md) to send metric alerts to a webhook.

| [Previous Admin Audit Logs](../../../../feature-management-experimentation/management-and-administration/api-best-practices/webhooks/admin-audit-logs.md) | [Next Metric Alerts](../../../../feature-management-experimentation/management-and-administration/api-best-practices/webhooks/metric-alerts.md) |

Last updated 25 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use the Impressions webhook to send Harness FME [impression](../../../../feature-management-experimentation/use-fme/feature-management/monitoring-and-analysis/impressions.md) data to the tools your team already uses, such as analytics platforms, data warehouses, or custom systems. This webhook helps engineering and product teams track feature flag evaluations and enrich their existing tracking pipelines.