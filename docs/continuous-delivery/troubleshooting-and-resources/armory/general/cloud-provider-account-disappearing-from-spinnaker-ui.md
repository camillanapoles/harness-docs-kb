---
title: "cloud-provider-account-disappearing-from-spinnaker-ui"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/cloud-provider-account-disappearing-from-spinnaker-ui.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

An organization may run into a problem in between deployments where a defined cloud provider account will disappear from the Spinnaker UI. This may lead to deployment failures and/or pipelines timeouts, due to Spinnaker being unable to discover the provider’s account.

### CauseDirect link to heading(cause)

This is known bug affecting Spinnaker versions older than 1.18.0. The issue stems from how clouddriver caches resources from deleted Spinnaker accounts, which does not purge the SQL cache automatically.

| [Previous Clean Up Schedule for Armory Scale Agent Operations Older than a Specific Time Period](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/clean-up-schedule-for-armory-scale-agent-operations-older-than-a-specific-time-period.md) | [Next Clouddriver agent names too long for the columns in Database](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/clouddriver-agent-names-too-long-for-the-columns-in-database.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.