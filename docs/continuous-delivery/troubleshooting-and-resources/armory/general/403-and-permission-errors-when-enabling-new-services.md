---
title: "403-and-permission-errors-when-enabling-new-services"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/403-and-permission-errors-when-enabling-new-services.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Armory has found that some customers enabling new services in Spinnaker may encounter various errors, including 403 access errors, when attempting to execute pipelines or perform other tasks. This issue can usually be related to changes in customer deployments related to policies on minimum access requirements.

### CauseDirect link to heading(cause)

As general guidance for account role access, the AWS Power User role should be used when granting permissions. However, customers may find that their internal security policy requires more granularly defined access.

| [Previous 400 Errors from Jenkins, even though JOBS can be seen in Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/400-errors-from-jenkins-even-though-jobs-can-be-seen-in-spinnaker.md) | [Next 403 Errors around GitHub access and Rate Limit Issues](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/403-errors-around-github-access-and-rate-limit-issues.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.