---
title: "setting-an-sql-cleanup-job-for-clouddriver"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/setting-an-sql-cleanup-job-for-clouddriver.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Spinnaker allows for the easy configuration of a cleanup job for the Clouddriver MySQL backend if it is enabled. This can be helpful to remove orphaned entries and maintain a reasonable size of the SQL backend. Enabling this setting causes clouddriver-caching's clean up agent to periodically purge old clusters and accounts. OSS recommends setting to true when using the Kubernetes provider.

### PrerequisitesDirect link to heading(prerequisites)

N/A

### InstructionsDirect link to heading(instructions)

**In Halyard:**

This would be added to the `clouddriver-local.yaml` file in the hal config profiles directory e.g. \(~/.hal/default/profiles/\) `sql.unknown-agent-cleanup-agent.enabled: true` Alternatively, Users can manually go into the MYSQL Database and remove the offending entries.

**In Operator:**

This can be set at **spec.spinnakerConfig.profiles.clouddriver** spec: spinnakerConfig: profiles: clouddriver: sql.unknown-agent-cleanup-agent.enabled: true Alternatively, Users can manually go into the MYSQL Database and remove the offending entries.

| [Previous Setting a Github Status Check on PR from a Pipeline Status](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/setting-a-github-status-check-on-pr-from-a-pipeline-status.md) | [Next Setting up and Querying FIAT backend in MySQL and Viewing Users that have Logged in to Spinnaker Usi](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/setting-up-fiat-backend-query-spinnaker.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.