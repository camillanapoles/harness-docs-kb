---
title: "replicaset-versioning-is-erratic-sometimes-will-work-sometimes-will-not"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/replicaset-versioning-is-erratic-sometimes-will-work-sometimes-will-not.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When trying to use ReplicaSet Versioning in order to maintain a solid backup system, an organization may run into a known issue where versioning will perform erratically and either not update the version at all or even revert the versioning number. Examplev000 > v001 > v002 > v003 > v002 > v003 Additionally, previous versions can be deleted after some time, which removes the value of having a backup.

### CauseDirect link to heading(cause)

For some of these issues, this is a cache invalidation issue which can arise in any Spinnaker or Armory version prior to 2.23.

The difference between older versions of Spinnnaker is that live manifest calls only searches for the live manifest of what’s it is currently deploying \(i.e. `replicaset $APPLICATION`\), while `2.23.x` does query all the related artifacts before evaluating runtime labels \(e.g. the previous versions currently deployed to get newer version\).

This can be observed in the `orca` logs when deploying applications, but as of version `2.23.x,` live manifests calls happen in `clouddriver`.

This issue can be exacerbated if an organization uses a stage called `Delete ReplicaSets` which is done via a `custom runJobManifest` instead of the Spinnaker-managed `Delete (Manifest)` stage,

These are most likely the reasons the Spinnaker cache becomes invalid and makes versioning run incorrectly on the next pipeline call. This can be erratic, especially if wait stages are used. If the caching agent happens to get a chance to refresh the cache before the next stage, these problems will not occur.

| [Previous Render and Validate Dinghy Pipelines with Armory CLI](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/render-and-validate-dinghy-pipelines-with-armory-cli.md) | [Next Resolve cluster-wide DockerHub Rate Limit Warning](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/resolve-cluster-wide-dockerhub-rate-limit-warning.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.