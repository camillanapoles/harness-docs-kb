---
title: "deployment-strategy-red-black-error-load-balancer-service-service-name-does-not-exist"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/deployment-strategy-red-black-error-load-balancer-service-service-name-does-not-exist.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

With the Deploy Strategy set to ***Red/Black***, and when deploying to Kubernetes using ***Kustomize***, the bake stage is successful and the service section is visible in the baked manifest. However the pipeline fails with the following error: `Load balancer service does not exist` The UI shows the following, for example:

### CauseDirect link to heading(cause)

This issue is related to the following Github issues:[https://github.com/spinnaker/spinnaker/issues/5040](https://github.com/spinnaker/spinnaker/issues/5040)[https://github.com/spinnaker/clouddriver/pull/5248](https://github.com/spinnaker/clouddriver/pull/5248) As reported, Kubernetes has a bug where it will not see the manifest properly and will therefore error out. When utilizing the `Deploy (Manifest)` stage with ***Red/Black rollout strategy***, a requirement of using this stage was for a `Service` to exist before running the stage in order to read its `selector` and apply it to the newly deployed replicaset. This requirement has been updated, so that now the `Service` will first be read from the stage manifest list, and if not found it will proceed with the same behaviour as before, reading it live from the cluster.

| [Previous Deployment fails with "Load balancer service does not exist" error](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/deployment-fails-with-load-balancer-service-does-not-exist-error.md) | [Next Deployments Cluster Tab missing "Undo Rollback" feature / Clusters Tab Missing Previously Available](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/deployments-cluster-tab-missing.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.