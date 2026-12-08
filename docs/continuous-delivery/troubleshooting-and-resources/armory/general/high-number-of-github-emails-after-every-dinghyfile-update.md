---
title: "high-number-of-github-emails-after-every-dinghyfile-update"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/high-number-of-github-emails-after-every-dinghyfile-update.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

After enabling the [Dinghy GitHub notifier](https://docs.armory.io/continuous-deployment/installation/armory-operator/op-manifest-reference/armory/#dinghy-parameters), users may find that there is additional comments in a Pull Request. This is so that Dinghy can provide more robust feedback information to the persons initiating the Pull Request to allow them to make decisions on the PR. A consequence is that users may experience a high number of emails generated after every update to a module that occurs. This is because module updates may have chain reactions to the multiple Dinghyfiles that may be using them.

### CauseDirect link to heading(cause)

After an update to a commonly used module, all of the associated pipelines are re-rendered, triggering a potentially high amount of API calls to Github. This in turn generates a lot of emails from Github and may potentially manifest itself by triggering rate-limits.

| [Previous Hashicorp Terraform GPG Rotation \(CodeCov vulnerability\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/hashicorp-terraform-gpg-rotation-codecov-vulnerability.md) | [Next Hitting annotation hard limit when deploying a Configmap/Secret \(Too long\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/hitting-annotation-hard-limit-when-deploying-a-configmap-secret-too-long.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.