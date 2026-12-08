---
title: "how-to-upgrade-operator"
path: /continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-upgrade-operator.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Armory provides Kubernetes Operators that make it easy to install, deploy, and upgrade Armory Enterprise or Spinnaker. The Operator contains software extensions to Kubernetes that make use of custom resources to manage applications and their components. It is recommended that customers only upgrade the Operator version, and do not modify individual container versions within the overall Pod, which can lead to errors and conflicts.

### PrerequisitesDirect link to heading(prerequisites)

Environment installed with Armory Operator: [https://docs.armory.io/continuous-deployment/installation/armory-operator/op-quickstart/](https://docs.armory.io/continuous-deployment/installation/armory-operator/op-quickstart/)

### InstructionsDirect link to heading(instructions)

Administrators are recommended to read the release notes first before upgrading. It is recommended that administrators read all release notes between their current deployed version and the version they will be upgrading to.[https://docs.armory.io/continuous-deployment/release-notes/rn-armory-operator/](https://docs.armory.io/continuous-deployment/release-notes/rn-armory-operator/) Follow the instructions here to proceed with Upgrading the Operator when necessary.[https://docs.armory.io/continuous-deployment/installation/armory-operator/op-manage-operator/\#upgrade-the-operator](https://docs.armory.io/continuous-deployment/installation/armory-operator/op-manage-operator/#upgrade-the-operator)

| [Previous How to troubleshoot and resolve Scale Agent error- "Not config file provided, using defaults; could](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-troubleshoot-and-resolve-scale-agent-error-not-config-file-provided-using-defaults-could-not.md) | [Next How to upload to AWS S3 from Armory CDSH / Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-upload-to-aws-s3-from-armory.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.