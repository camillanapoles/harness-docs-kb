---
title: "custom-runjobs-intermittently-failing-cannot-access-properties-of-application"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/custom-runjobs-intermittently-failing-cannot-access-properties-of-application.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

On an intermittent basis, pipelines that are deploying on Kubernetes targets fail on different custom run job stages. This could manifest in a few different ways, mainly with failure errors such as:`Cannot access properties of application , Required permissions READ.`

### CauseDirect link to heading(cause)

It may be that the configuration has defined two different Clouddriver accounts that are associated with the same namespace, so when the stage completes versus when it doesn't - it depends on which Clouddriver account was picked at ***runtime***. Another reason may be is that the permissions given on the two different Clouddriver accounts are different.

| [Previous Critical Technical Notifications](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/critical-technical-notifications.md) | [Next Custom runjobs intermittently failing with "Access denied to application" error](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/custom-runjobs-intermittently-failing-with-access-denied-to-application-error.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.