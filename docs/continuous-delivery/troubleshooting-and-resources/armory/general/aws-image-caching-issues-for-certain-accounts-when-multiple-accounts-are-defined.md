---
title: "aws-image-caching-issues-for-certain-accounts-when-multiple-accounts-are-defined"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/aws-image-caching-issues-for-certain-accounts-when-multiple-accounts-are-defined.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

The stage `Find image from Cluster` fails to find images that that belong to certain AWS accounts on Spinnaker versions earlier than 2.23.3, when multiple accounts are defined.

### CauseDirect link to heading(cause)

There was an issue with Spinnaker versions 2.23 and earlier where Clouddriver fails to cache images that belong to the first account \(alphabetically\) for each region. For example, in a region \(e.g. us-east-1\) with accounts named `Edith`, `Milton`, and `Pixel`, `Edith`’s images do not get cached.

| [Previous When using aws-iam-authenticator, fail to read namespaces and failing to deploy to k8s clusters](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/aws-iam-authenticator-fail-to-read-namespaces-and-failing-to-deploy-to-k8s.md) | [Next AWS Lambda & Custom Webhook Stages](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/aws-lambda-and-custom-webhook-stages.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.