---
title: "set-the-alert-baseline-treatment"
path: /feature-management-experimentation/use-fme/release-monitoring/alerts/set-the-alert-baseline-treatment.md
depth: 4
in_degree: 0
out_degree: 3
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The alert baseline treatment is used if an alert policy has been created. When there is an active alert policy, then the feature flag's alert baseline treatment is compared against all the other treatments when metrics are calculated.

Get access to alert policies by contacting your customer success manager or [support@split.io](mailto:support@split.io) and we’ll enable in your account.

The alert baseline treatment is set on a feature flag's Definition tab. The alert baseline treatment can be any treatment that meets the following criteria:
- It is within a specific targeting rule that you want to be alerted on.
- It is incorporated into a percentage allocation of a targeting rule.
- The percentage allocation to this treatment is more than 0%.

Note that **alert not possible if selected** is beside the treatment that does not meet the criteria above. Learn more about [Configuring metric alerting](../../../../feature-management-experimentation/use-fme/release-monitoring/metrics/setup/metric-alert-policy.md) and .

| [Previous Alerts](../../../../feature-management-experimentation/use-fme/release-monitoring/alerts.md) | [Next Alerts and Monitoring](../../../../feature-management-experimentation/use-fme/release-monitoring/alerts/index.md) |

Last updated 1 month ago

Was this helpful?