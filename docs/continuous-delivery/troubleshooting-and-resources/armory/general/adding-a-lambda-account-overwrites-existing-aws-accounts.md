---
title: "adding-a-lambda-account-overwrites-existing-aws-accounts"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/adding-a-lambda-account-overwrites-existing-aws-accounts.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Adding a Lambda account removes all of the previously configured AWS accounts.

### CauseDirect link to heading(cause)

This typically happens when multiple accounts are defined in separate places. Spring will NOT merge these together and will instead use one and overwrite the other.

| [Previous Adding a group with many members to application times out in GCP](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/adding-a-group-with-many-members-to-application-times-out-in-gcp.md) | [Next Adding Additional Policies and Access to an EKS Cluster](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/adding-additional-policies-and-access-to-an-eks-cluster.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.