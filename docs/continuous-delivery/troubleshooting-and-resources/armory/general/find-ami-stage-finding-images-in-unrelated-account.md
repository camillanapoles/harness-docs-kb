---
title: "find-ami-stage-finding-images-in-unrelated-account"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/find-ami-stage-finding-images-in-unrelated-account.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When using the Find AMI by Tag stage in Spinnaker, an organization may find that it pulls AMIs from unrelated accounts from the same organization. Example, an organizations Production Server can see the AMIs for a Staging or a Test Server. This can cause problems with pipelines as the wrong AMI might be used causing delays and failure to deploys.

### CauseDirect link to heading(cause)

There have been various causes for this, as it has been an issue for some time with various fixes being implemented. [https://docs.armory.io/docs/release-notes/rn-armory-spinnaker/armoryspinnaker\_v2-23-3/\#aws-image-caching](https://docs.armory.io/continuous-deployment/release-notes/rn-armory-spinnaker/armoryspinnaker_v2-23-3/#aws-image-caching) The current iteration of this issue appears to be related to how Orca, Clouddriver and AWS communicate. When Orca makes the call to Clouddriver to get the images it doesn’t pass the account, only the tags so it finds first the image available with the requested tags. As organizations can reuse tags on different accounts, this can cause confusion when the Find AMI by Tag stage brings back an AMI from a different account.

| [Previous FIAT unable to start in a CloudFoundry Environment](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/fiat-unable-to-start-in-a-cloudfoundry-environment.md) | [Next FLUSHALL on Spinnaker's Redis Cache](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/flushall-on-spinnakers-redis-cache.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.