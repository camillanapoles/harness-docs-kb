---
title: "403-errors-around-github-access-and-rate-limit-issues"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/403-errors-around-github-access-and-rate-limit-issues.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Customers may encounter 403 errors around GitHub either as a part of their calls to retrieve Artifacts, Dinghy, or other services. There are a variety of reasons why this may happen, but customers will often see that their CloudDriver logs will indicate the following errors:

`com.netflix.spinnaker.clouddriver.artifacts.exceptions.FailedDownloadException: Unable to determine the download URL of artifact Artifact(type=github/file, customKind=false, name=null, version=main, location=null, reference=https://api.github.com/, metadata={}, artifactAccount=, provenance=null, uuid=null): Received 403 status code from api.github.com`

or a 403 Status in their Spinnaker UI Console

### CauseDirect link to heading(cause)

Multiple factors may be causing a Github 403 status.

| [Previous 403 and Permission Errors when Enabling New Services](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/403-and-permission-errors-when-enabling-new-services.md) | [Next Access denied to application on Deploy Stage without application WRITE permissions](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/access-denied-to-application-on-deploy-stage-without-application-write-permissions.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.