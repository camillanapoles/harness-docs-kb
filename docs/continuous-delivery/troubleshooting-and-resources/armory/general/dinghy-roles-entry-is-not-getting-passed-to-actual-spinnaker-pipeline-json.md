---
title: "dinghy-roles-entry-is-not-getting-passed-to-actual-spinnaker-pipeline-json"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-roles-entry-is-not-getting-passed-to-actual-spinnaker-pipeline-json.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

An organization may find that that `roles` entry in a Dinghy file will not get injected to the Pipeline JSON which is a requirement for triggering Pipelines with permissions. This can cause blockages, delays, and database errors from so many failed pipelines.

### CauseDirect link to heading(cause)

This is a known bug with Dinghy, and how it parses app metadata and reads longer logs. This bug will prevent the roles entry from being read correctly which then leads to permissions failures. This bug affects all Dinghy versions

| [Previous Dinghy rendering failures - Forbidden- Access denied to application \(Access Rights Verified\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-rendering-failures-forbidden-access-denied-to-application-access-rights-verified.md) | [Next Dinghy skips updating pipeline when local module is changed](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/dinghy-skips-updating-pipeline-when-local-module-is-changed.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.