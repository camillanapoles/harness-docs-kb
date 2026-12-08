---
title: "troubleshooting"
path: /feature-management-experimentation/use-fme/release-monitoring/alerts/troubleshooting.md
depth: 4
in_degree: 6
out_degree: 3
images_b64: 0
---
## Next stepsDirect link to heading(next-steps)
- Go to [Automated alerts and notifications](../../../../feature-management-experimentation/use-fme/release-monitoring/alerts/automated-alerts-and-notifications/index.md) to set up significance alerts for feature flags.
- Go to [View triggered alerts](../../../../feature-management-experimentation/use-fme/release-monitoring/alerts/view-triggered-alerts.md) to review the alerts that have fired.

| [Previous View triggered alerts](../../../../feature-management-experimentation/use-fme/release-monitoring/alerts/view-triggered-alerts.md) | [Next Alert Policies](../../../../feature-management-experimentation/use-fme/release-monitoring/alerts/alert-policies.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

In rare cases, you may find that a metric degradation alert or feature flag significance alert did not fire as you expected. The chart below is designed to help you determine the cause and help you make any needed adjustments. It outlines the required conditions for metric and feature flag alerts.

**Applies to Metric alerts**

**Applies to Feature flag alerts**

**Cause of alert not firing**

**Additional details**

✓

✓

No percentage targeting rule is set.

For a metric to detect a statistically significant impact, a feature flag must have at least two treatments in a percentage targeting rule. One of these treatments must be the alert baseline treatment. The percentage targeting rule is set on a feature flag’s Definition tab, under the **Distribute treatments as follows** radio button.

✓

✓

No alert baseline treatment is selected, or the alert baseline treatment is not included in a percentage targeting rule.

For an alert to fire, the alert baseline treatment must be included in one of the targeting rules and be allocated more than 0% of traffic. For more information, review .

✓

✓

The feature flag has changed version.

An alert is fired when a metric measures a significant impact for the *currently active version* of a feature flag.

✓

✓

The sample size in the feature flag is too low to detect a significant change.

For an alert to fire, the sample size of each treatment \(defined for a feature flag\) must reach the *experiment setting*. For example, if the experiment setting is 300, then the alert minimum sample size is also 300 \(however, if you set a number lower than 200, Harness FME uses a minimum sample size of 200 for alerting\). For most situations, we recommend using a minimum sample size of 355.

✓

×

Traffic type mismatch between metric and feature flag definitions.

For an alert to fire, the traffic type of the metric that measures a significant impact must match the traffic type of a feature flag. Check that the *Select traffic type* value on the metric’s Metric definition tab matches the *Traffic type* shown under a feature flag’s Details.

✓

×

Environment mismatch between metric alert policy and feature flag definition.

For an alert to fire, the alert policy that detects a significant impact must match the Environment of the rules of the feature flag. Check that the *Choose your environment* value in the alert condition on the metric’s Alert policy tab matches the Environment selected when viewing the feature flag’s Targeting rules.

✓

×

Alert policy threshold has changed.

An alert becomes inactive and ‘Auto resolved due to threshold change’ is displayed in the metric alert’s Activity column on the feature flag's Alerts tab, if the alert policy's degradation threshold was increased \(to a level where the alert policy would no longer measure a significant impact\) during the monitoring period.

✓

×

Alert policy was deleted.

An alert becomes inactive and ‘Alert policy deleted’ is displayed in the metric alert’s Activity column on the feature flag's Alerts tab, if the alert policy fired and was deleted during the monitoring period.

✓

×

The metric definition has changed.

An alert becomes inactive and shows ‘Auto resolved by metric edited’ in the activity column on the feature flag's Alerts tab, if the metric \(where the alert policy is defined\) was edited during the monitoring period.

×

✓

Feature flag alerting is disabled for the feature flag.

Follow the instructions outlined in to ensure alerting is enabled for the feature flag.

×

✓

No key metrics are selected for the feature flag.

Feature flag alerting is currently only supported for key metrics. You can add key metrics on the feature flag’s Metrics impact tab.

×

✓

The key metric did not reach significance through the statistical approach used for alerting.

In rare instances, measurements reported in a feature flag alert may slightly differ from the metric impact result displayed on the metric card in the Harness FME UI. The following differences may also cause an alert notification not to fire as expected:
- *Fixed horizon* is the testing method selected in experiment settings, but all significance alerts use the *sequential testing* method.
- *Multiple comparison correction* \(MCC\) is applied in the experiment settings, but significance alerts do not yet support MCC.