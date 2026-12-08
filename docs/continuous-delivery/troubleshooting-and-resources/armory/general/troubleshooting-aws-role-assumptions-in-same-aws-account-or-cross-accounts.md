---
title: "troubleshooting-aws-role-assumptions-in-same-aws-account-or-cross-accounts"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/troubleshooting-aws-role-assumptions-in-same-aws-account-or-cross-accounts.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Administrators may encounter role-assumption planning complications. This article is created to help with some of the role-assumption issues. The most relevant Spinnaker services that won't be able to make a role assumption in AWS but may still rely heavily on it are:
- `Clouddriver` When defining providers for accounts and Lambda targets\* `Terraformer` When running Terraform actions in the same AWS account or cross-accounts.\* `Kayenta` When setting metrics, configuration, and object storage Depending on a company's setup and security policy, these situations can be challenging.

### CauseDirect link to heading(cause)

An incorrect role assumptions setup in AWS might occur due to various reasons:
- complex configurations\* security policies around AWS cross-account role assumptions

| [Previous Troubleshoot Baking Helm 3 Charts](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/troubleshoot-baking-helm-3-charts.md) | [Next Troubleshooting Gate/Deck CORS Issues](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/troubleshooting-gate-deck-cors-issues.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.