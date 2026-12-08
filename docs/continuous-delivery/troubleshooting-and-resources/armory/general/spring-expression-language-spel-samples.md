---
title: "spring-expression-language-spel-samples"
path: /continuous-delivery/troubleshooting-and-resources/armory/general/spring-expression-language-spel-samples.md
depth: 4
in_degree: 3
out_degree: 2
images_b64: 0
---
### IntroductionDirect link to heading(introduction)

Spring Expression Language \(SpEL\) is a powerful tool that can help customers with a variety of tasks around pipelines. This can include passing information to subsequent stages and transforming information that was provided from previous stages. Customers wanting to see some larger examples of how SpEL can be leveraged, can take a look at the following KB articles that provide some real-life situations where SpEL helps solve some common issues from customers:
- Passing Rosco-Packer information to subsequent stages: [https://support.armory.io/support?id=kb\_article\_view&sysparm\_article=KB0010305](https://support.armory.io/support?id=kb_article_view&sysparm_article=KB0010305)
- Using SpEL to add Target Groups in a Deployment Pipeline for AWS CloudFormation: [https://support.armory.io/support?id=kb\_article\_view&sysparm\_article=KB0010280](https://support.armory.io/support?id=kb_article_view&sysparm_article=KB0010280) Below are some common usage examples of using in Evaluate Variables stage and Check Preconditions stages

### PrerequisitesDirect link to heading(prerequisites)

Spinnaker is configured.

### InstructionsDirect link to heading(instructions)

#### Sample 1: Evaluate a Job stage's statusDirect link to heading(sample-1-evaluate-a-job-stages-status)

Pipeline sample: a job stage followed by an evaluate stage Evaluate Variables Configuration, provides the `status` value of the stage as the output

`${#stage('Job 4390')['status']}​`

#### Sample 2: Capture Job Stage Output ValueDirect link to heading(sample-2-capture-job-stage-output-value)

Evaluate Variables Configuration, provides the particular output from the previous stage. Outputs the sample named `a` from the stage.

`${#stage("Job 4390").outputs.a}`

#### Sample 3: Call parameter valueDirect link to heading(sample-3-call-parameter-value)

Evaluate Variables Configuration. Pulls the parameters called `a1` from the stage

`${parameters.a1}`

#### Sample 4: Call parameter all valuesDirect link to heading(sample-4-call-parameter-all-values)

Evaluate Variables Configuration. Pulls the parameter all values from the stage

`${parameters.values()}`

#### Sample 5: Use java classDirect link to heading(sample-5-use-java-class)

Evaluate Variables Configuration. Implementing `Java class` for evaluations.

`${new java.lang.String(parameters.a1).contains("a")}`

`${new java.lang.String(a).indexOf(':')}`

`${new java.lang.String(a).substring(1,8)}`

#### Sample 6: Use Helper functionsDirect link to heading(sample-6-use-helper-functions)

Evaluate Variables Configuration. Simple values output transformations. `alphanumerical` command returns only A-z and 0-9 values from the parameter `a1`.

`${#alphanumerical('a1')}`

`Map01` example shows how to make equivalent value maps. `readJson` inputs a JSON string into a Map so that it can be processed further. In this example, it is reading it from the `map01` values.

afterDeployServerGroup.size\(\) sizeOfAfter-sizeOfAlready delta > 0

Expression: errorCreated

### Reference:Direct link to heading(reference)

[Use the Spring Expression Language \(SpEL\) in Spinnaker Pipelines](https://docs.armory.io/continuous-deployment/spinnaker-user-guides/expression-language/) [Pipeline Expressions Guide](https://spinnaker.io/docs/guides/user/pipeline/expressions/) [Pipeline Expression Reference](https://spinnaker.io/docs/reference/pipeline/expressions/)

| [Previous Splunk AMI Issues - IO WAIT Warning, Connection Lost/Splunk Crashed with Splunk Service](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/splunk-ami-issues-io-wait-warning-connection-lost-splunk-crashed-with-splunk-service.md) | [Next Spring Expression Language Tricks](../../../../continuous-delivery/troubleshooting-and-resources/armory/general/spring-expression-language-tricks.md) |

Last updated 4 days ago

Was this helpful?
```
{"a":1,"b":2}

${#readJson(map01)}​

 
```deployedServerGroups``` command takes the name of the deploy stage and then returns the Server Group created by the stage
```deployedServerGroups[0].serverGroup``` command returns the first value in the list.

${#deployedServerGroups()}
${deployedServerGroup[0].serverGroup}

 ````
### Sample 7: Capture Webhook Stage Output Values <a href="#sample-7-capture-webhook-stage-output-values" id="sample-7-capture-webhook-stage-output-values"></a>
Pipeline sample: a webhook stage followed by an evaluate stage 
Evaluate Variables Configuration captures the webhook stage values specified.  In the example, it is the ```WebhookBefore``` stage and the output values.

```${#stage("WebhookBefore").context.webhook.body}​```html
### Sample 8: Capture the Size of Map of JSON <a href="#sample-8-capture-the-size-of-map-of-json" id="sample-8-capture-the-size-of-map-of-json"></a>

Evaluate Variables Configuration. Size evaluates the size of the list and returns the count on the size.

``````${alreadyDeployedBeforeRun.size()}​``````html
### Sample 9: Use toString().contains() <a href="#sample-9-use-tostringcontains" id="sample-9-use-tostringcontains"></a>

Evaluate Variables Configuration. Checks to see if the string is contained within the value. 

```${alreadyDeployedBeforeRun.toString().contains(deployedServerGroupName)}```html
### Sample 10: Perform Calculations <a href="#sample-10-perform-calculations" id="sample-10-perform-calculations"></a>
Evaluate Variables Configuration.
```
```html
### <a href="#" id=""></a>
### Sample 11: Use expression in Check Preconditions stage <a href="#sample-11-use-expression-in-check-preconditions-stage" id="sample-11-use-expression-in-check-preconditions-stage"></a>
Pipeline sample: an evaluate stage followed by a Check Preconditions stage
Define Check Preconditions

Edit Precondition to use Expression:
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.