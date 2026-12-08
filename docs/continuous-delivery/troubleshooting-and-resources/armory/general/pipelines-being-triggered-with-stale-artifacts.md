---
title: "pipelines-being-triggered-with-stale-artifacts"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/pipelines-being-triggered-with-stale-artifacts.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

After a Spinnaker upgrade, one or more pipelines is triggered with old/stale artifacts. This can be caught by the build number moving back on the affected pipelines from a bigger to a smaller value \(eg. from build \# 100 to 20\). This behaviour has been observed on pipelines with an ECR and Jenkins trigger.

### CauseDirect link to heading(cause)

While the cause has not yet been confirmed, the culprit is suspected to lie with leftover stale data in Orca's queue, left in there prior to the upgrade.

| [Previous Pipelines as Code \(Dinghy\) starts with multipleBranchesEnabled- true even though it has been explici](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pipelines-as-code-dinghy-starts-with-multiplebranchesenabled.md) | [Next Pipelines with GAE gitHttpsUsername/gitHttpsPassword fail with 'Not authorized' Exception](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pipelines-with-gae-githttpsusername-githttpspassword-fail-with-not-authorized-exception.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.