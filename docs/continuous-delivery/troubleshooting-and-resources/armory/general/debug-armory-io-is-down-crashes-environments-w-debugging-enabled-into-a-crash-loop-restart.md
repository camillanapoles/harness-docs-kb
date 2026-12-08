---
title: "debug-armory-io-is-down-crashes-environments-w-debugging-enabled-into-a-crash-loop-restart"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/debug-armory-io-is-down-crashes-environments-w-debugging-enabled-into-a-crash-loop-restart.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Note: This article is for internal use only debug.armory.io becomes unavailable and as a result, Crashloop Restarts will happen for Terraformer and Dinghy. As an example, Dinghy was failing to startup after a restart hence not usable The Full RCA for the incident is found here: [https://armory.slab.com/posts/5-16-2021-debug-armory-io-rca-internal-777v0u67](https://armory.slab.com/posts/5-16-2021-debug-armory-io-rca-internal-777v0u67)

### CauseDirect link to heading(cause)

armory-kube GKE cluster health for debug.armory.io was not in a good place. As per Christos' investigation
- Node pool workers are not able to join the Kubernetes control plane. Both the control plane and the node pool is running in 1.17.17-gke.4900
- Unable to issue any kubectl commands; Failing with x509 cert error for the Control plane certificates.

| [Previous Execution Repository Compression Rollback for Downgrades to Versions Incompatible with Compression](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/db-compression-rollback.md) | [Next Debugging Deployment Errors](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/debugging-deployment-errors.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.