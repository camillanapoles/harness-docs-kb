---
title: "bitbucket-cloud-vs-bitbucket-on-premises"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/bitbucket-cloud-vs-bitbucket-on-premises.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

BitBucket Cloud and BitBucket on Premises APIs are divergent from each other up until certain versions. Some references may break due to API changes in future versions poorly communicated to the public. For example, [https://support.armory.io/support?id=kb\_article\_view&sysparm\_article=KB0010059](https://support.armory.io/support?id=kb_article_view&sysparm_article=KB0010059) has happened previously for BitBucket On-Prem, but it also happens between On-Prem and Cloud. When testing Bitbucket issues, it is important to match the customer's versions and types. So, if a customer is using the cloud, the solution needs to be developed for the cloud version tested and verified with the cloud version. If a customer uses an On-Prem version, we have to use the same On-Prem version to test and verify.

| [Previous Best practices for deploying and scaling Clouddriver HA services](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/best-practices-for-deploying-and-scaling-clouddriver-ha-services.md) | [Next BitBucket Webhook Fails with Unknown Bitbucket Event Type in Dinghy](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/bitbucket-webhook-fails-with-unknown-bitbucket-event-type-in-dinghy.md) |

Last updated 1 month ago

Was this helpful?