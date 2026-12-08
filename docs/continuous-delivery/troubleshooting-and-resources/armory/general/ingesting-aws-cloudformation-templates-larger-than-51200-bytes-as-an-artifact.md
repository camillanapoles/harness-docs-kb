---
title: "ingesting-aws-cloudformation-templates-larger-than-51200-bytes-as-an-artifact"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/ingesting-aws-cloudformation-templates-larger-than-51200-bytes-as-an-artifact.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Executing an AWS CloudFormation Template which is larger than 51200 bytes as an artifact leads to the following error in Spinnaker when using the CloudFormation Stage `'templateBody' failed to satisfy constraint: Member must have length less than or equal to 51200`

### CauseDirect link to heading(cause)

The process of ingesting an Artifact, even from S3, is to take the artifact into Spinnaker so it can be manipulated and used across stages. At that point, the file is no longer being ingested direction from S3, and is therefore, constrained by the AWS file size limitations outlined here:[https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-limits.html](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-limits.md)

| [Previous Infrastructure Tab not Showing Correct Deployment Details](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/infrastructure-tab-not-showing-correct-deployment-details.md) | [Next Ingesting Metrics from Observability Plugin to Datadog](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/ingesting-metrics-from-observability-plugin-to-datadog.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.