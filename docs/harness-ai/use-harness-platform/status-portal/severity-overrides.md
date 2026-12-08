---
title: "severity-overrides"
path: /harness-ai/use-harness-platform/status-portal/severity-overrides.md
depth: 3
in_degree: 2
out_degree: 2
images_b64: 0
---
### What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)

By the end of this topic, you will know how to:
- Identify a severity mismatch for your account.
- Request a severity override from Harness Support.
- Verify the corrected severity, SLA, and uptime values.
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you request a severity correction, ensure you have the following:
- **Harness account access**: An active Harness account with the personalized status portal enabled. Go to [Status Portal](../../../harness-ai/use-harness-platform/status-portal.md) for setup and usage details.
- **Incident timing**: You must submit your request within 30 days of the incident resolution date. Requests submitted after this window cannot be processed. Confirm this window with your support representative before raising a request.
* * *

### What a severity override changesDirect link to heading(what-a-severity-override-changes)

When a severity override is applied to your account for a specific incident and time range:
- The incident severity is updated on your personalized status portal.
- Your SLA calculation is recalculated to reflect the corrected severity.
- Historical uptime is updated for the affected time range.

Overrides apply only to your account and do not affect other customers' status portal views.
* * *

### Request a severity overrideDirect link to heading(request-a-severity-override)

1

### Identify the severity mismatchDirect link to heading(identify-the-severity-mismatch)

Review the incident on your personalized status portal. Note the incident name, the published severity, and the severity your account actually experienced.

2

### Contact Harness SupportDirect link to heading(contact-harness-support)

Open a support ticket through the standard support process. Include the following details:
- **Incident name or ID**: The incident you are requesting an override for.
- **Expected severity**: The severity level that matches your account's actual experience.
- **Time range**: The start and end times of the impact on your account.
- **Justification**: A brief description of why the published severity does not match your experience.

3

### Validation and processingDirect link to heading(validation-and-processing)

Harness Support reviews your request and validates whether a severity mismatch exists. If the mismatch is confirmed, the override is processed for your account, incident, and time range.

4

### Verify the overrideDirect link to heading(verify-the-override)

After the override is complete, verify that the corrected severity, SLA, and uptime values appear on your personalized status portal.
* * *

### TroubleshootingDirect link to heading(troubleshooting)

The severity on the status portal has not changed after submitting a request

Severity overrides require validation and processing by Harness Support. Contact your support representative to check the status of your request. If the override has been processed and the severity has not updated, confirm that you are viewing the correct incident and time range on your status portal.

An override request was rejected

Harness Support validates each request to confirm that a severity mismatch exists. If the published severity matches the impact on your account, the request is not processed. Contact your support representative for details on why the mismatch could not be confirmed.
* * *

### Related articlesDirect link to heading(related-articles)
- [Status Portal](../../../harness-ai/use-harness-platform/status-portal.md): Monitor the health and uptime availability of your cluster and enabled modules.

| [Previous Status Portal](../../../harness-ai/use-harness-platform/status-portal.md) | [Next Pipelines](../../../harness-ai/use-harness-platform/pipelines.md) |

Last updated 5 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The personalized status portal shows how each incident affected your specific account. Sometimes the published severity does not match what your account actually experienced. When this happens, you can request a severity override through [Harness Support](mailto:support@harness.io). After the override is processed, your status portal reflects the corrected severity, and your SLA and historical uptime figures are recalculated.