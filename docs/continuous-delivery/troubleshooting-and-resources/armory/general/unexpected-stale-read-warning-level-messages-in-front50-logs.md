---
title: "unexpected-stale-read-warning-level-messages-in-front50-logs"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/unexpected-stale-read-warning-level-messages-in-front50-logs.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Warning-level log messages may appear in a user's Front50 logs that look something along the lines of:

`| 2021-10-14 15:23:23.548 WARN 1 --- [pool-6-thread-3] c.n.s.f.m.s.DefaultServiceAccountDAO : Unexpected stale read for 9135a6cb-d088-4cde-82c2-bfc354d4abfd@managed-service-account (current: Mo |` This may also manifest in the form of applications, pipelines, notifications or execution history not loading at all, or displaying incorrectly in the Spinnaker UI.

### CauseDirect link to heading(cause)

Since Front50 stores and serves metadata out of an in-memory cache, there may have been or currently is an outage with the currently configured object store. This may also occur after migrating the Spinnaker instance to another \(for example, a Disaster Recovery\) location, but not moving Operator's object store configuration to the replicated object store.

| [Previous Unable to see the accounts listed when using the App Engine plugin in a pipeline](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/unable-to-see-the-accounts-listed-when-using-the-app-engine-plugin-in-a-pipeline.md) | [Next Uninstalling Armory Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/uninstalling-armory-spinnaker.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.