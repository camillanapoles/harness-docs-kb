---
title: "error-displayed-on-the-ui-exception-resolve-target-manifest"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/error-displayed-on-the-ui-exception-resolve-target-manifest.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

In deployments and replicasets utilizing the delete and scale manifest stages, when the oldest or the newest version is attempted to be deleted, the following error is observed: Exception \(Resolve Target Manifest\) No manifests matching \(account: spinnaker, location: default, kind: deployment, app testartifactrepo, cluster: deployment frontend, criteria: oldest\) found The UI shows the following:

### CauseDirect link to heading(cause)

The error observed is due to bug affecting all dynamic actions with Kubernetes objects. This is related to strategy selected during deployment, and the value set for `max versions to keep`. If the chosen strategy disables old replicas when the new one is ready, then it is not required that the replicas be manually disabled or deleted.

```
```
| [Previous Error - Credential not found \(AWS\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/error-credential-not-found-aws.md) | [Next Error when deploying manifest kind CSIDriver with Armory Agent](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/error-when-deploying-manifest-kind-csidriver-with-armory-agent.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.