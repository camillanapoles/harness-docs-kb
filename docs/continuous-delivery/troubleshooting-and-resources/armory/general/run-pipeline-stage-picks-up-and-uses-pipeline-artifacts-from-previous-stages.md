---
title: "run-pipeline-stage-picks-up-and-uses-pipeline-artifacts-from-previous-stages"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/run-pipeline-stage-picks-up-and-uses-pipeline-artifacts-from-previous-stages.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When Deploying a Pipeline that consists of multiple `run pipeline` stages, the artifacts from the initial stage are saved in a cache and can be used in subsequent stages. However, this may not be the ideal behavior for some pipelines, especially for Canary processes. As an example and test of how this can be an issue,
- Run a canary analysis pipeline with Canary Enabled first. \* If the execution is successful, it may be necessary to run the same Canary Analysis pipeline with the Canary disabled around 5-10 times to deploy it to 5-10 different K8s clusters.\* The runs after the initial execution will use the Canary Artifacts produced in the initial stage into the subsequent stages, possibly leading to a conflict.

### CauseDirect link to heading(cause)

The default behavior is to pass artifacts downstream to other pipelines running from the parent pipeline. There is no explicit method to turn this setting off via the Spinnaker Console UI. However, users can define a value to adjust this behavior and prevent the artifacts from passing into subsequent pipelines.

| [Previous Run Job - Producing Artifacts](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/run-job-producing-artifacts.md) | [Next RunJob Does not Execute Due to Write Permissions in FIAT](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/runjob-does-not-execute-due-to-write-permissions-in-fiat.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.