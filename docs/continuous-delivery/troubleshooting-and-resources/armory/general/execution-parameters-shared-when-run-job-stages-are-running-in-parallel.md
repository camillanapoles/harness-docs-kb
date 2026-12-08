---
title: "execution-parameters-shared-when-run-job-stages-are-running-in-parallel"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/execution-parameters-shared-when-run-job-stages-are-running-in-parallel.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

When two separate Run Job stages are executing simultaneously with identical names in the `metadata.name` field, job execution parameters are shared between both pipelines. This may result in pipeline failure, however they may not fail if the Job configuration is still valid. In this case, the issue can still cause a number of incidents, including:
- Deploying to incorrect location\* Notifications sent to the wrong contact\* Incorrect parameters being passed onto an external tool

### CauseDirect link to heading(cause)

Armory 2.22 introduces a breaking change where Spinnaker no longer automatically appends a unique suffix to the name of jobs created by the Kubernetes Run Job stage. More info: [Release Notes for Armory Enterprise v2.22.2](https://docs.armory.io/continuous-deployment/release-notes/rn-armory-spinnaker/armoryspinnaker_v2-22-2/#suffix-no-longer-added-to-jobs-created-by-kubernetes-run-job-stage) In practice, this means that the Kubernetes provider assumes both configurations are referring to the same Job, since they are both running under the same `metadata.name`. When the parallel execution is triggered, the Kubernetes provider tries to modify the existing Job instead of creating a new one.

| [Previous Exception Starting Plugin in Orca](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/exception-starting-plugin-in-orca.md) | [Next ExecutionID & StageID are not unique in the webhooks sent by Spinnaker CustomWebhook stages](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/executionid-and-stageid-are-not-unique-in-the-webhooks-sent-by-spinnaker-customwebhook-stages.md) |

Last updated 4 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.