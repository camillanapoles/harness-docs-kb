---
title: "igor-pod-not-running-or-starting-up-when-configuring-pipeline-triggers-500-internal-server-error"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/igor-pod-not-running-or-starting-up-when-configuring-pipeline-triggers-500-internal-server-error.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

After configuring new repositories as part of a pipeline trigger strategy, users are noticing error messages such as `500 - Internal Server Error` in the UI, with the `Igor pod` not running.

### CauseDirect link to heading(cause)

Igor's start-up is dependent on having either `CI integration`, or `Docker Registry` enabled.

| [Previous During Migration to IAM for Service Accounts, CloudDriver in HA returns error- Access Denied Service](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/iam-serviceac-migration-access-denied.md) | [Next Impersonate a User for ServiceNow Troubleshooting \(ServiceNow Admins\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/impersonate-a-user-for-servicenow-troubleshooting-servicenow-admins.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.