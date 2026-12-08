---
title: "clouddriver-agent-names-too-long-for-the-columns-in-database"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/clouddriver-agent-names-too-long-for-the-columns-in-database.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Logs and names that are created and sent to the database are too long to fit inside the column in the database leading to truncated names and compiling errors. This causes CloudDriver-Caching log errors.

### CauseDirect link to heading(cause)

This can be caused by adding resource names into logs, or any situation where an individual resource or artifact being logged is too long to fit in the columns of the database. which can go over the column limitations in databases \(RDS, MySQL, Redis\)This issue currently relates to a known Spinnaker Issue and has a Github Issue raised. [https://github.com/spinnaker/spinnaker/issues/5600](https://github.com/spinnaker/spinnaker/issues/5600)

| [Previous Cloud provider account disappearing from Spinnaker UI](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/cloud-provider-account-disappearing-from-spinnaker-ui.md) | [Next clouddriver-caching errors \\| ClusteredAgentScheduler - Unable to run agents](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/clouddriver-caching-errors-clusteredagentscheduler-unable-to-run-agents.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.