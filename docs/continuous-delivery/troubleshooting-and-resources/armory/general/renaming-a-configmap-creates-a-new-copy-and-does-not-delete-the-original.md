---
title: "renaming-a-configmap-creates-a-new-copy-and-does-not-delete-the-original"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/renaming-a-configmap-creates-a-new-copy-and-does-not-delete-the-original.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When a ConfigMap is modified or renamed, a new copy is created. The ConfigMap with the original name is not impacted or deleted.

### CauseDirect link to heading(cause)

Retaining previous versions of resources like ConfigMaps is the intended behavior. According to Spinnaker's default Resource Management Policy - if a resource is versioned, it is **always** deployed with a new sequence number, in the format of `vNNN`, unless no change has been made to it. This is the default behavior for resources like ConfigMaps and ReplicaSets, which don't have their own built-in update policies.

| [Previous Remove Ability to Manually Trigger Pipelines](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/remove-ability-to-manually-trigger-pipelines.md) | [Next Renaming An Application in Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/renaming-an-application-in-spinnaker.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.