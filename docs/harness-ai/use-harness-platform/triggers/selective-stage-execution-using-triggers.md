---
title: "selective-stage-execution-using-triggers"
path: /harness-ai/use-harness-platform/triggers/selective-stage-execution-using-triggers.md
depth: 3
in_degree: 4
out_degree: 4
images_b64: 0
---
### RequirementsDirect link to heading(requirements)

Make sure that you have met the following requirements:
- You have a Harness pipeline with a .
- You have set the service and infrastructure as runtime inputs so that you can provide the value in **Trigger>** **Configuration** tab.

### Execute a specific pipeline stage using triggersDirect link to heading(execute-a-specific-pipeline-stage-using-triggers)

Complete the following steps to configure a trigger that executes a specific stage:
1. Select a pipeline whose stage you want to execute using triggers.
2. Make sure that the **Selective Execution Settings>** [**Allow selective stage\(s\) executions?**](../../../harness-ai/use-harness-platform/pipelines/run-specific-stage-in-pipeline.md) in **Advanced Options** of the pipeline is set to **Yes**.

3. When you create a trigger, in the **Configuration** tab, select the stages you want to execute.


Here is a sample trigger YAML:

### Next stepsDirect link to heading(next-steps)

Go to the [Triggers overview](../../../harness-ai/use-harness-platform/triggers/triggers-overview.md) to review other trigger types.

| [Previous Trigger pipelines using custom triggers](../../../harness-ai/use-harness-platform/triggers/trigger-deployments-using-custom-triggers.md) | [Next Passing data in custom triggers](../../../harness-ai/use-harness-platform/triggers/custom-trigger-passing-data.md) |

Last updated 1 month ago

Was this helpful?
```
trigger:
name: stage3Trigger
identifier: stage3Trigger
enabled: true
description: ""
tags: {}
stagesToExecute:
 - stage3
orgIdentifier: NgTriggersOrg
projectIdentifier: viniciusTest
pipelineIdentifier: ThreeStagesPipeline
source:
 type: Webhook
 spec:
  type: Custom
  spec:
   payloadConditions: []
   headerConditions: []
inputYaml: |
 pipeline:
  identifier: ThreeStagesPipeline
  stages:
   - stage:
     identifier: stage3
     type: Custom
     variables:
      - name: stage3var
       type: String
       value: stage3Var
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can set webhook triggers to run specific pipeline stages using the [Allow selective stage\(s\) executions?](../../../harness-ai/use-harness-platform/pipelines/run-specific-stage-in-pipeline.md) option.

Harness variable expressions are not supported in triggers for pipeline or stage variables.