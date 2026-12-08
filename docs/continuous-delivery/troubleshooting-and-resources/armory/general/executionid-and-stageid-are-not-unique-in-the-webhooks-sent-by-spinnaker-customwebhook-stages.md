---
title: "executionid-and-stageid-are-not-unique-in-the-webhooks-sent-by-spinnaker-customwebhook-stages"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/executionid-and-stageid-are-not-unique-in-the-webhooks-sent-by-spinnaker-customwebhook-stages.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

Pipelines on separate applications are invoked by custom webhooks with the same stage and Execution IDs.

This is observed in the custom webhook where both the pipelines the same custom webhook stage invokes: `X-Execution-Id: ""` and `X-Stage-Id: ""` Spinnaker is expecting that the above values will be ***unique per stage invocation***. The following shows an example where it is not the case: First Pipeline:

```perl
{
 "type": "PIPELINE",
 "id": "0123",
 "application": "",
 "name": "",
 "buildTime": 1622432694880,
 "canceled": false,
 "limitConcurrent": true,
 "keepWaitingPipelines": false,
 "stages": [
  {
   "id": "0123",
   "refId": "1",
.....
......
........

  "failPipeline": false,
    "customHeaders": {
     "X-Stage-Id": [
      "012345678"
     ],
     "X-Execution-Id": [
      "016789"
     ],
     "X-Execution-User": [
      "sample@sample.com"
     ],
     "Content-Type": [
      "application/json"
     ]
    },
```
Second Pipeline:

In the example, both pipeline stages have a different Stage ID but the webhook that is invoked is identical in both pipelines.

In an ideal scenario they should refer to the unique Stage and Execution IDs.

### CauseDirect link to heading(cause)

This issue exists within Orca and the evaluation of SPeL expressions on the CustomWebhook stages and is traced back to the following Spinnaker OSS issue [https://github.com/spinnaker/spinnaker/issues/5910](https://github.com/spinnaker/spinnaker/issues/5910). Running into this OSS issue causes the baked CRD to be deployed with evaluated the SpEL expressions of the CustomWebhook stages.

| [Previous Execution parameters shared when Run Job stages are running in parallel](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/execution-parameters-shared-when-run-job-stages-are-running-in-parallel.md) | [Next Executions after Migrating to Terraformer are delayed or take a lot more time to execute](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/executions-after-migrating-to-terraformer-are-delayed-or-take-a-lot-more-time-to-execute.md) |

Last updated 1 month ago

Was this helpful?
```
{
 "type": "PIPELINE",
 "id": "0456",
 "application": "",
 "name": "",
 "buildTime": 1622255063387,
 "canceled": false,
 "limitConcurrent": true,
 "keepWaitingPipelines": false,
 "stages": [
  {
   "id": "0456",
   "refId": "1",
....
....
.....

```
"X-Stage-Id": [
"012345678"
],
"X-Execution-Id": [
"016789"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.