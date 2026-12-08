---
title: "kubernetes-service-name-change-creates-a-new-service-old-service-not-deleted"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/kubernetes-service-name-change-creates-a-new-service-old-service-not-deleted.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When modifying the k8s manifest to change the service name, a new service is getting generated. The old service is not getting deleted automatically. Manual service delete needs to be done.

### CauseDirect link to heading(cause)

This is working as expected. Kubernetes does not delete the old service as it is a function that can break other functions elsewhere. It will rely on a manual judgement from the user to complete the "cleanup"

| [Previous Kubernetes Namespaces still appearing after deletion in Spinnaker UI](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/kubernetes-namespaces-still-appearing-after-deletion-in-spinnaker-ui.md) | [Next Kubernetes V1 Provider Removed](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/kubernetes-v1-provider-removed.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.