---
title: "rosco-cannot-set-environment-variables-in-packer-bakes"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/rosco-cannot-set-environment-variables-in-packer-bakes.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Customers may observe that Rosco does not seem to set environment variables for certain AMI bakes. For example, when the issue occurs, builds would have the problem where the first AMI bake of a package version works, but subsequent bakes don't pick up the artifact name, resulting in the baked AMI not having the app installed.

### CauseDirect link to heading(cause)

This issue is likely due to Packer, and not Spinnaker/Rosco. These bake failures occur when the environment variables/tags are not being picked up by Packer's Powershell scripts. Since Rosco is a services that wraps the Packer application, its responsibility is to pass those tags down to Packer. However Packer itself has had a [history of issues in picking up the variables/tags](https://github.com/hashicorp/packer/issues?q=is%3Aissue+is%3Aopen+powershell), and is not related to Rosco itself. Armory can provide some methods to consider so that Rosco and Packer explicitly set them.

| [Previous Rosco's bakesCompleted\_seconds\_count metric unavailable in Prometheus](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/rosco-bakescompleted-seconds-count-metric-unavailable-in-prometheus.md) | [Next Rosco will crash causing a failed pipeline erratically](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/rosco-will-crash-causing-a-failed-pipeline-erratically.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.