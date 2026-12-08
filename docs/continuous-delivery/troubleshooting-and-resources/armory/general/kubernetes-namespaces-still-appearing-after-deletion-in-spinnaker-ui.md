---
title: "kubernetes-namespaces-still-appearing-after-deletion-in-spinnaker-ui"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/kubernetes-namespaces-still-appearing-after-deletion-in-spinnaker-ui.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Kubernetes accounts that are removed and deleted from Spinnaker configuration are still showing up in the UI with old resources. When attempting to interact with these resources there is an error and users cannot use them.

### CauseDirect link to heading(cause)

This can happen if the environment runs Clouddriver with an SQL backend.There is an issue with the SQL backend where it doesn't respect the resource TTLs \([https://github.com/spinnaker/spinnaker/issues/4803](https://github.com/spinnaker/spinnaker/issues/4803)\).

| [Previous Kubernetes and Docker Accounts are not visible in Spinnaker Console UI](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/kubernetes-and-docker-accounts-are-not-visible-in-spinnaker-console-ui.md) | [Next Kubernetes Service Name Change Creates A New Service \(old service not deleted\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/kubernetes-service-name-change-creates-a-new-service-old-service-not-deleted.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.