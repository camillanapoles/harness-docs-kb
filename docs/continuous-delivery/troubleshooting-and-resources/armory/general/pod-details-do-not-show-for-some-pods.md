---
title: "pod-details-do-not-show-for-some-pods"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/pod-details-do-not-show-for-some-pods.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

In the Spinnaker Console UI, Pod details are not showing up on the right panel for some pods. This issue is observed indefinitely on some pods, and can be seen with other deployments on the same cluster. The element issue can happen suddenly. Previously the pod details could be viewed for the same deployments. The UI shows the following: The issue can also manifest itself in applications when attempting to list the namespace in the Kubernetes account. The other namespaces are not seen on the Infrastructure tab. The UI shows the following:

### CauseDirect link to heading(cause)

This issue is tied to reaching limits in `tp caching`, `performance`, or a combination of both. It may also be tied back to changes to the permissions applied on the Kubernetes Service Account

| [Previous Pipelines with GAE gitHttpsUsername/gitHttpsPassword fail with 'Not authorized' Exception](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pipelines-with-gae-githttpsusername-githttpspassword-fail-with-not-authorized-exception.md) | [Next Pods Going to Unhealthy State due to Zombie Processes](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pods-going-to-unhealthy-state-due-to-zombie-processes.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.