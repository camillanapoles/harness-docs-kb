---
title: "difference-in-the-deployment-phase-takes-and-the-service-boot-time"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/difference-in-the-deployment-phase-takes-and-the-service-boot-time.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Users may notice that the ***deployment phase*** of a pipeline takes a long time, in comparison with ***service boot time***. For example, the deployment phase may take around 15 minutes, but the service boot time is significantly lower \(e.g. less than 1 minute\). The following screen shows an example:

This may impact the environment as the user would need to wait until the entire pipeline completes before a rollback can be executed.

### CauseDirect link to heading(cause)

This issue can be due to cache and cleanup not being configured.

| [Previous Determine or Check the Environment's Spinnaker Version](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/determine-or-check-the-environments-spinnaker-version.md) | [Next Differences Between GitHub and GitRepo Artifacts and Choosing the Right Artifact Type](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/differences-between-github-and-gitrepo-artifacts-and-choosing-the-right-artifact-type.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.