---
title: "what-spinnaker-services-can-be-affected-apply-opa-policy"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/what-spinnaker-services-can-be-affected-apply-opa-policy.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

When designing OPA policies, customers can write a policy to affect a Spinnaker Service, but it cannot evaluate and provide feedback for that service. This is because OPA policies can only be applied to some core Spinnaker services

### PrerequisitesDirect link to heading(prerequisites)

OPA and Policy Engine should be enabled. [https://docs.armory.io/continuous-deployment/armory-admin/policy-engine/policy-engine-enable/policy-engine-plug-enable/](https://docs.armory.io/continuous-deployment/armory-admin/policy-engine/policy-engine-enable/policy-engine-plug-enable/)

### InstructionsDirect link to heading(instructions)

Policies for Policy Engine can be enabled for the following services:
- Gate\* Front50\* CloudDriver\* Orca OPA allows admins to set rules and policies and evaluate whether the policy is met or not on a Pass-Fail basis. As an example, a policy applied on Front50 will affect whether a pipeline can be saved. For more Policy Engine information, please visit our Docs site [https://docs.armory.io/armory-enterprise/armory-admin/policy-engine/policy-engine-use/example-policies/](https://docs.armory.io/plugins/policy-engine/use/example-policies/)

| [Previous WaitForClusterShrinkTask of stage shrinkCluster times out after 30 minutes](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/waitforclustershrinktask-of-stage-shrinkcluster-times-out-after-30-minutes.md) | [Next What to Consider When Using Terraformer with the Provisioner, Local-Exec](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/what-to-consider-when-using-terraformer-with-the-provisioner-local-exec.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.