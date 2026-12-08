---
title: "perform-clean-up-after-pipeline-fails-trigger-pipeline-when-another-is-canceled-successful-failed"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/perform-clean-up-after-pipeline-fails-trigger-pipeline-when-another-is-canceled-successful-failed.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

This KB teach you how to always run a pipeline. For example if you want to perform cleanup after a pipeline runs even if stages fail on the pipeline

### PrerequisitesDirect link to heading(prerequisites)

You need to have your pipeline already created. We will call it **Deploy Pipeline**.

### InstructionsDirect link to heading(instructions)

Create a new pipeline in this case called **Cleanup Pipeline**. Add an Automated trigger to the Cleanup Pipeline. Type: Pipeline Application: Spinnaker application name in where your Deploy Pipeline lives. Pipeline: Name of your Deploy Pipeline. Pipeline status:

Successful: Will trigger when Deploy Pipeline runs Successfully Failed: Will trigger when the Deploy Pipeline fails or if it's cancelled. Canceled: Will trigger when the Deploy Pipeline is cancelled.

**Note:** This clean up pipeline will be triggered twice if you enable both the Failed and Canceled checkbox and you cancel the Deploy Pipeline.

| [Previous Pausing in-flight Kubernetes deployments in Spinnaker](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pausing-in-flight-kubernetes-deployments-in-spinnaker.md) | [Next Unable to pick up the CredentialsTypeProperties bean and map it to Customer ArtifactCredentials](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/pick-up-credentialstypeproperties.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.