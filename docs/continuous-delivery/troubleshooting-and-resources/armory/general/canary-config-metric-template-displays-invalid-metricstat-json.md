---
title: "canary-config-metric-template-displays-invalid-metricstat-json"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/canary-config-metric-template-displays-invalid-metricstat-json.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When trying to configure a metric template \(for example, *AWS Cloudwatch*\), the UI keeps throwing the following error: `Invalid MetricStat JSON: should NOT have additional properties​`

### CauseDirect link to heading(cause)

The JSON format is not valid for the metric provider ingestion. In this example, for AWS Cloudwatch, the specific issue here is not the validity of the JSON format itself but the case of the Metric Elements portion of the Payload and the particular formatting rules of AWS Cloudwatch. Customers should review the payload with the provider ingesting the metrics. They should see if there are unique considerations when formatting the payload.

| [Previous Can Users' Level of Access in the Armory Console be Restricted using RBAC](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/can-users-level-of-access-in-the-armory-console-be-retricted-using-rbac.md) | [Next Cancel a Stuck Pipeline](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/cancel-a-stuck-pipeline.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.