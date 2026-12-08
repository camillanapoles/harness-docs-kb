---
title: "how-to-parse-terraform-plan-status-code-for-your-spinnaker-pipeline-logic"
path: /continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-parse-terraform-plan-status-code-for-your-spinnaker-pipeline-logic.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

When using Armory's Terraform Plan stage - you can use SpEL \(Pipeline Expression\) to retrieve the exitcode.
- 0 = Succeeded with empty diff \(no changes\)\* 1 = Error\* 2 = Succeeded with non-empty diff \(changes present\) `${#stage("Terraform Plan").outputs.status.code}` The pipeline expression can be used in a "Check Preconditions" stage in order to assert a particular value for the status code before proceeding or terminating the pipeline. Alternatively, the expression can be used in the "Execution Options" under a "Manual Judgment" stage so you can bypass the Manual Judgement stage when you want to automatically apply a change.

### PrerequisitesDirect link to heading(prerequisites)

Armory Terraformer enabled

### InstructionsDirect link to heading(instructions)

Check out this video for a demonstration:

| [Previous How to override Spinnaker's default signer encryption algorithm for S3](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-override-spinnakers-default-signer-encryption-algorithm-for-s3.md) | [Next How to Pass Artifacts from a Parent Pipeline to a Child Pipeline using matchArtifacts](../../../../continuous-delivery/troubleshooting-and-resources/armory/how-tos/how-to-pass-artifacts-from-a-parent-pipeline-to-a-child-pipeline-using-matchartifacts.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.