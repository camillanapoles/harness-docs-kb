---
title: "event-listener-step"
path: /continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/event-listener-step.md
depth: 5
in_degree: 0
out_degree: 3
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to for the step to listen for.
- How to , including **Success Criteria** and **Failure Criteria**.
- How to in your success criteria.
- How to interpret and a .
* * *

## Key featuresDirect link to heading(key-features)
- **Webhook Event Handling**
Processes incoming webhook events to either resume or fail pipeline execution based on the event payload.
- **Success/Failure Criteria**
 - Harness uses **JEXL expressions** to define success and failure conditions.
 - **Success Criteria** \(required\) is always evaluated first and takes precedence. If success criteria is met, the pipeline resumes.
 - **Failure Criteria** \(optional\) is evaluated only if the success criteria is **not** met. If the failure criteria is met, the step fails and the corresponding failure strategy \(step or stage-level\) is applied.
 - If no failure criteria is provided, the step continues to wait for an event that meets the success criteria until the timeout is reached.
- **Event-Driven**
Eliminates the overhead of polling by listening for relevant events as they occur.

## Configure a webhookDirect link to heading(configuring-an-webhook)

For more information on how to create a webhook, go to .

## Configure the Event Listener stepDirect link to heading(configuring-an-event-listener-step)

Follow these steps to set up a **Google Cloud Run Service** in Harness:

Here is an interactive guide to setup your Event Listener Step pipeline.

This step is available in **Deploy Stages** and **Custom Stages**.
1. **Add Step**
Click **Add Step** and select **Event Listener Step**.
2. **Name & Time-Out**
Provide a **Name** and **Time-out** value for the step.
3. **Webhook Selection**
Choose a **Webhook** to trigger pipeline execution based on incoming events.
4. **Success Criteria**
  - Provide a **JEXL expression** that defines when the pipeline should succeed.
  - Once the success criteria is met, the pipeline resumes with a **SUCCESS** status.
5. **Failure Criteria**
  - Provide a **JEXL expression** that defines when the pipeline should fail.
  - If failure criteria is met \(and success criteria is not already met\), the pipeline fails.
  - **Note**: Success criteria is evaluated first. If success criteria passes, the failure criteria is not considered.
6. **Input Variables**
  - Optionally, define input variables that can be used within your success/failure JEXL expressions.
7. **Output Variables**
  - \(Optional\) Specify any variables you want to make available for later steps in the pipeline.

## Use input and output variables in success criteriaDirect link to heading(using-input-and-output-variables-in-success-criteria)

You can also use input variables defined in the **Event Listener step configuration** to evaluate incoming payloads dynamically.

### Reference input variablesDirect link to heading(referencing-input-variables)

Use this format to reference an input variable:

Valid: `<+spec.inputVariables.inputVarA>`

Invalid: `$inputVar` \(shell-style syntax is not supported\)

For example, to compare an input variable with a payload field:

`<+event.payload.action> == <+spec.inputVariables.inputVarA>`

### Reference output variablesDirect link to heading(referencing-output-variables)

To compare event payloads with a known output or expression from another step:

`<+event.payload.someField> == <+someOtherStep.output.outputVarB>`

## Use casesDirect link to heading(use-cases)

The following examples show how Harness evaluates success and failure criteria against a sample webhook payload.

Use cases

Suppose the webhook payload received is:
1. Success Criteria: `<+event.payload.action> == "SUCCESS"`

Since action is "SUCCESS", the success criteria is met and the step succeeds.
1. Success Criteria: `<+event.payload.action> == "SUCCESS"` Failure Criteria: `<+event.payload.webhook> == "EventListenerTest"`

Both conditions are met \(action is "SUCCESS" and webhook is "EventListenerTest"\). Because success criteria is evaluated first, the step succeeds.
1. Success Criteria: `<+event.payload.action> == "Null"` Failure Criteria: `<+event.payload.webhook> == "EventListenerTest"`

The success criteria fails \(action is not "Null"\). The failure criteria passes \(webhook is "EventListenerTest"\). The step fails.
1. Neither Criteria Met

If neither the success nor failure criteria is met, the step waits for additional events that might match until the time-out is reached.

## Sample pipeline YAMLDirect link to heading(sample-pipeline-yaml)

The following is a sample pipeline YAML for the Event Listener step.

Sample YAML
* * *

## Next stepsDirect link to heading(next-steps)
- [HTTP step](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/http-step.md): Run HTTP methods and validate assertions in your pipeline.
- [Email step](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/email-step.md): Send emails to users and teams during a pipeline execution.

| [Previous Utilities](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities.md) | [Next HTTP step](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/http-step.md) |

Last updated 1 month ago

Was this helpful?
```
<+spec.inputVariables.inputVarA>
```
```
{
 "event": "ping",
 "data": {
  "success": true
 },
 "webhook": "EventListenerTest",
 "action": "SUCCESS"
}
```
```
pipeline:
 name: Event-Listener
 identifier: EventListener
 projectIdentifier: projectIdentifier
 orgIdentifier: default
 tags: {}
 stages:
  - stage:
    name: stage1
    identifier: stage1
    description: ""
    type: Custom
    spec:
     execution:
      steps:
       - step:
         type: EventListener
         name: EventListener_1
         identifier: EventListener_1
         spec:
          webhookIdentifier: Event_listener
          successCriteria: <+event.payload.action>=="SUCCESS"
          failureCriteria: <+event.payload.action>=="FAILURE"
         timeout: 10m
    tags: {}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Event Listener step introduces an event-driven mechanism to Harness pipelines, eliminating the need for polling and improving performance. Instead of continuously checking for status updates, this step reacts to **webhook events** in real time to determine whether a pipeline should resume or fail based on predefined conditions.