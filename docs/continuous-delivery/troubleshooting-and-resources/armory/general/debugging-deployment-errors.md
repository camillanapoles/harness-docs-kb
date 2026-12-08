---
title: "debugging-deployment-errors"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/debugging-deployment-errors.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When deploying to a new Kubernetes cluster for the first time, you might receive this error: `deployKubernetesManifest.deployKubernetesManifst.deployment.Error reading kind [deployment].`

### CauseDirect link to heading(cause)

Typically this is caused by one of the following issues:
- Your kubeconfig for the cluster is not properly configured.\* The namespace used in the deployment manifest does not match the namespaces allowed as defined in your .hal/config.

| [Previous debug.armory.io is Down, Crashes Environments w/ Debugging Enabled into a crash loop restart](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/debug-armory-io-is-down-crashes-environments-w-debugging-enabled-into-a-crash-loop-restart.md) | [Next Debugging Slow Orca Performance](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/debugging-slow-orca-performance.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.