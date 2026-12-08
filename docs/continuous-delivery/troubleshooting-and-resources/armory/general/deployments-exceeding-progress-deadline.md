---
title: "deployments-exceeding-progress-deadline"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/deployments-exceeding-progress-deadline.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

During long deployments, it's possible for Spinnaker to error out and fail without a major reason. Error codes may relate to timeouts.

### CauseDirect link to heading(cause)

This can be due to a Kubernetes error that deals with the `manifest.yml` that is being deployed. This error directly correlates to the `progressDeadlineSeconds` variable in the `manifest.yml` file

| [Previous Deployments Cluster Tab missing "Undo Rollback" feature / Clusters Tab Missing Previously Available](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/deployments-cluster-tab-missing.md) | [Next Deployments on PCF fail with invalid size for application memory.](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/deployments-on-pcf-fail-with-invalid-size-for-application-memory.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.