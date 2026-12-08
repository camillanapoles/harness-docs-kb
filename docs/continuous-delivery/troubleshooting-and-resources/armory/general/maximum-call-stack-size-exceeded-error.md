---
title: "maximum-call-stack-size-exceeded-error"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/maximum-call-stack-size-exceeded-error.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IssueDirect link to heading(issue)

An organization may encounter an error of `Maximum call stack size exceeded` when attempting to deploy a pipeline. The logs will show the call stack increasing in size until reaching some arbitrary limit. The pipeline will not deploy correctly.

### CauseDirect link to heading(cause)

This error means that somewhere in the pipeline code, a function or stage is being called which in turn calls another function or stage and so forth, until you hit the call stack limit. An example would be a pipeline Json that has an incorrect dependency, such as a stage that depends on a non-existing stage.

```php
"stages": [

 {

  "application": “$CLIENT-generic-service-example-preGA-test",

  "failPipeline": true,

  "name": "Deploy Application Test",

  "pipeline": "97723e2b-18e9-4bcb-a79c-990c0cfd7a5c",

  "pipelineParameters": {

  "requiresApproval": "${trigger['parameters']['testRequiresApproval']}"

  },

  "refId": "deployAppTest",

  "requisiteStageRefIds": [],

  "stageEnabled": {

  "expression": "trigger['artifacts'][0]['version'].matches(\"(pull-|master-|release-).*\") && trigger['parameters']['deployToTest'] == \"true\"",

  "type": "expression"

  },

  "type": "pipeline",

  "waitForCompletion": true

 },

 {

  "name": "Deploy Application Production",

  "pipeline": "2ee35d72-1925-455d-a2e9-9e57d2aa3a6c",

  "requiresApproval": "${trigger['parameters']['prodRequiresApproval']}"

  },

  "refId": "deployAppProd",

  "deployAppUat"

  ],

  "expression": "trigger['artifacts'][0]['version'].matches(\"(master-|release-).*\") && (trigger['parameters']['deployToTest'] == \"true\" || trigger['parameters']['deployToUat'] == \"true\") && trigger['parameters']['deployToProd'] == \"true\"",

  },

 }

 ],
```
| [Previous Manual Installation of Project Aurora for Spinnaker™ \(No Helm\)](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/manual-installation-of-project-aurora-for-spinnaker-no-helm.md) | [Next Metric data does not flow into Splunk despite setting up HEC Connection](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/metric-data-does-not-flow-into-splunk-despite-setting-up-hec-connection.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.