---
title: "updating-spinnaker-stops-dinghy-from-updating-existing-pipelines"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/updating-spinnaker-stops-dinghy-from-updating-existing-pipelines.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

After updating Dinghy to 2.18.x \(from 2.17.x\), pre-existing pipelines cease to function. Note: New pipelines are unaffected and will function as usual.

### CauseDirect link to heading(cause)

The following change was implemented in 2.18.1 to Dinghy:[https://docs.armory.io/docs/release-notes/rn-armory-spinnaker/armoryspinnaker\_v2-18-1/\#dinghy-open-core---60cb2f53b0247e](https://docs.armory.io/continuous-deployment/release-notes/rn-armory-spinnaker/armoryspinnaker_v2-18-1/#dinghy-open-core---60cb2f53b0247e)Code Change:[https://github.com/armory/dinghy/commit/1de073e38fbd4de5f1b27216981dc69a19dbece8](https://github.com/armory/dinghy/commit/1de073e38fbd4de5f1b27216981dc69a19dbece8) As advised in the update, there is a change in how the master branch is referenced and stored as a key in REDIS. Previously, the `refs/heads/` path, was added to the key stored in REDIS, and this was since removed from the keys for cleaner operation.

| [Previous Updates of Previously Cached gitrepo Fails on Artifact Fetches](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/updates-of-previously-cached-gitrepo-fails-on-artifact-fetches.md) | [Next Upgrading from 2.19.x to 2.20.x Error Authenticating Against EKS Clusters \(heptio-authenticator-aws\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/upgrade-error-authenticating-against-eks-clusters-heptio-authenticator-aws.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.