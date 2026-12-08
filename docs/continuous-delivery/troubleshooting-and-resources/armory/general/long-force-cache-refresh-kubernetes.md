---
title: "long-force-cache-refresh-kubernetes"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/long-force-cache-refresh-kubernetes.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

A long Kubernetes manifest deploy, scale, or undo rollout stage, and more specifically a `Force Cache Refresh` task that lasts 12 minutes is a sign of Orca being unable to acknowledge the cache refresh that occurred in Clouddriver

### CauseDirect link to heading(cause)

Several stages require that the target manifest be updated in the cache and do it via a `Force Cache Refresh` task. The `manifestName` is a representation of the manifest you’re targeting that Orca will use when inspecting cached values \(from Clouddriver\). It is made of the Kubernetes kind and the manifest name. Earlier versions of Spinnaker were incorrectly saving the kind as is.

| [Previous Locked Pipelines Cannot be Unlocked Except by Admin Access Users When Using "Run As"](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/locked-pipelines-cannot-be-unlocked-except-by-admin-access-users-when-using-run-as.md) | [Next Manual Installation of Project Aurora for Spinnaker™ \(No Helm\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/manual-installation-of-project-aurora-for-spinnaker-no-helm.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.