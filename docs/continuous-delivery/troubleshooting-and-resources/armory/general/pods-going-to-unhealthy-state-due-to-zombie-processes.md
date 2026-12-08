---
title: "pods-going-to-unhealthy-state-due-to-zombie-processes"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/pods-going-to-unhealthy-state-due-to-zombie-processes.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Every 2-3 days, some or all of your pods may start to go unhealthy. Checking processes reveals that there are zombie SSL processes that are defunct but not shutting down, eventually slowing and crashing both pods as well as kubectl and Docker. This problem can happen on any OS or Cloud, if you have TLS enabled and Monitoring set upApplies to:EKSAWSKubernetesUbuntuDocker

### CauseDirect link to heading(cause)

There is a bug or issue with healthchecks/livenessProbe and SSL. Every 10 seconds, \(or however long between health checks\) the service will create a new process but fail to remove it. This zombie process will take up space and resources, until so many are spawned that it will crash the pod it’s supposed to be checking on.

| [Previous Pod details do not show for some pods](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pod-details-do-not-show-for-some-pods.md) | [Next Pods Running Jobs or Scripts Remain After Completed State](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pods-running-jobs-or-scripts-remain-after-completed-state.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.