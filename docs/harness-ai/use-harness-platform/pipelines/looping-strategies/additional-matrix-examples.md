---
title: "additional-matrix-examples"
path: /harness-ai/use-harness-platform/pipelines/looping-strategies/additional-matrix-examples.md
depth: 4
in_degree: 4
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How and when to use each pattern.
- How to create for complex iteration scenarios.
- How to use , multiple dimensions, or entire matrix strategies to make pipelines flexible.
- How to use from pipeline variables, trigger payloads, or previous step outputs.
- How to use in matrix strategies.
* * *

## Matrix versus loop patternsDirect link to heading(matrix-versus-loop-patterns)

A matrix is a pattern that iterates over a series of elements. You might know this as a loop or for loop. The examples below compare how you would write a traditional loop to iterate over a series of elements versus how you would use a matrix strategy in Harness to achieve the same effect.

### Basic loopDirect link to heading(basic-loop)

With a basic loop, you provide a list of elements and iterate over the list. In a Harness pipeline, the iterations can be individual steps or entire stages.

For example, assume you want to repeat an entire stage for each item in a list.

As a `for` loop, you might write something like this:

As a matrix in a Harness pipeline, you would write:

In your steps, you use expressions to indicate where you want to insert the matrix values. For example, the above example would be referenced by `<+matrix.listOfString>`.

### Nested loopsDirect link to heading(nested-loops)

Just as you can write nested `for` loops, you can create nested matrices in Harness.

Here is an example of nested `for` loops in Python:

To create nested, multi-dimensional matrices in Harness, you add another list of values to iterate over.

For example, this matrix iterates over each item in `listB` for each item in `listA`:

This matrix produces a total of nine iterations:
- `a` \+ `some`, `a` \+ `random`, `a` \+ `list`
- `b` \+ `some`, `b` \+ `random`, `b` \+ `list`
- `c` \+ `some`, `c` \+ `random`, `c` \+ `list`

Referencing values from nested matrices is the same as with one-dimensional matrices. In your steps, you use expressions to indicate where you want to insert the matrix values. For example, in the above example, to refer to the elements from `listA`, you would use the expression `<+matrix.listA>`, and to refer to elements from `listB`, you would use the expression `<+matrix.listB>`.
* * *

## Basic matrix patternsDirect link to heading(basic-matrix-patterns)

The simplest form of a matrix strategy is one-dimensional. It includes a single list of values to iterate over.

This example loops over a series of JDK versions.

A one-dimensional matrix is the only form of matrix strategy that you can also define in a . For example:
* * *

## Fixed-value matrix examplesDirect link to heading(fixed-value-matrix-examples)

The following examples use fixed values for matrix strategy dimensions.

### Run an app on multiple browsers and operating systemsDirect link to heading(run-an-app-on-multiple-browsers-and-operating-systems)

Suppose you have a pipeline that builds a Go app, and you want to test the app on three different platforms and three different browsers. In the stage or step where you test the app, you can define a matrix strategy that loops over your desired `browser` and `os` values, for example:

The `browser` and `os` are the dimensions of your matrix. When you write matrix strategies in Harness, each matrix dimension consists of a user-specified tag with a comma-separated list of values.

Use `maxConcurrency` to specify the maximum number of instances that can run at once. This example matrix has nine combinations. Rather than overload the build infrastructure with nine concurrent runs, setting `maxConcurrency` to `3` limits the pipeline to three concurrent runs. The remaining combinations are queued while the first three run.

### Deploy multiple services to multiple environmentsDirect link to heading(deploy-multiple-services-to-multiple-environments)

You can use a matrix strategy on a Deploy stage to deploy multiple services to multiple environments. The following example includes dimensions to deploy three services on two environments. It uses to ignore one combination, and it sets to `2`.

The `service` and `environment` are the dimensions of the matrix. Each matrix dimension consists of a user-specified tag with a comma-separated list of values.

In a pipeline where you use the above matrix strategy, use the expression `<+matrix.service>` on the Service tab of the Deploy stage to call the `service` values.
* * *

## Runtime input for matrix valuesDirect link to heading(runtime-input-for-matrix-values)

You can use [runtime input](../../../../harness-ai/use-harness-platform/variables-and-expressions/runtime-inputs.md) \(`<+input>`\) for individual matrix dimension values or for entire matrix strategies.

When you run the pipeline, you are prompted to provide the values \(which you can provide as an array\) or the entire strategy definition, depending on how you specified the runtime input.

### Use runtime input for one dimensionDirect link to heading(use-runtime-input-for-one-dimension)

To use runtime input for the values in a matrix dimension, enter `<+input>` in your pipeline YAML:

For example, the matrix strategy used in the following pipeline would prompt you to provide a list of values for `goVersion` at pipeline runtime:

Pipeline YAML example

Here is an example of a possible input set for this pipeline:

Input set YAML example

### Use runtime input for multiple dimensionsDirect link to heading(use-runtime-input-for-multiple-dimensions)

You can use runtime input for multiple dimensions in a matrix. You can also use a combination of runtime input and other values \(such as fixed values, expressions, or complex JSON\). For example, the following matrix strategy uses runtime input for two dimensions and fixed values for the third dimension.

The number of instances generated by this strategy depends on the number of values you provide for each runtime input. It is a good idea to include `maxConcurrency` with this strategy in case a lot of values are provided.

Here is a YAML example of a pipeline with the above matrix strategy:

Pipeline YAML example

Here is an example of a possible input set for this pipeline. Note that `tags` is not included because those values are fixed values.

Input set YAML example

### Use runtime input for the entire matrix strategyDirect link to heading(use-runtime-input-for-the-entire-matrix-strategy)

To require runtime input for an entire matrix strategy, use `matrix: <+input>`. You must provide the entire matrix strategy when you run the pipeline.

For example, use this when you need to input different dimensions, values, and exclusions at runtime.

Here is an example of a pipeline that uses runtime input for the entire matrix strategy:

Pipeline YAML example

Here is an example of an input set for this pipeline:

Input set YAML example
* * *

## Expression-based matrix valuesDirect link to heading(expression-based-matrix-values)

You can use expressions as values for matrix dimensions. You can also use expressions to extract values from elsewhere, such as from pipeline or stage variables.

For example, the following pipeline uses a matrix strategy that loops over a series of Jira issues. The issue numbers are derived from the pipeline variable `jiraTickets`, which is populated at runtime \(as indicated by its value `<+input>`\). The matrix strategy uses an expression with the split method to separate the individual issue numbers from the pipeline variable: `<+<+pipeline.variables.example>.split(',')>`.

Pipeline YAML example
* * *

## Matrix values from trigger payloadsDirect link to heading(matrix-values-from-trigger-payloads)

To provide the axis value from a trigger, use [codebase expressions](../../../../docs/continuous-integration/use-ci/codebase-configuration/built-in-cie-codebase-variables-reference.md) or to define the axis values.

For example:

You can use `<+trigger.payload.PATH_IN_JSON>` to , such as `<+trigger.payload.pull_request.user.login>`.
* * *

## Complex JSON values in matricesDirect link to heading(complex-json-values-in-matrices)

If you are not sure about the value of an item in a pipeline, you can store it as a JSON string instead. This way, if an object is an output of the previous step, you can use the JSON functor to get a list from that object.

The following example shows a pipeline that provides a custom object using JSON functor. The matrix strategy references a pipeline variable containing the JSON object.

Pipeline YAML example

Escaping is required for some punctuation. Note the use of double quotes around the entire object.

Also, when an expression is used in a JSON string, it must be wrapped in quotation marks, for example, `<+pipeline.variables.version>` in the above pipeline YAML.

### Extract a specific value from a matrix axisDirect link to heading(extract-a-specific-value-from-a-matrix-axis)

To use one value from a matrix axis list without hardcoding it, for example, the first environment in the list, use `json.format` and `jq` to extract it instead of hardcoding the value or its index.

This requires **Enable JSON support for expressions** to be turned on. Go to **Project Settings** -> **Default Settings** -> **Pipelines** -> **Enable JSON support for expressions**, and set it to **true**. Go to for more details. Ensure `jq` is available wherever the script runs.

Given the following matrix:

In a Shell Script step, run:

This returns the first value of the `env` axis:

The same expression works for matrices with multiple axes. For example, given:

The script returns the first value of each axis:

### Generate random integers using a matrix and then find their aggregate sumDirect link to heading(generate-random-integers-using-a-matrix-and-then-find-their-aggregate-sum)

This example uses a matrix strategy to generate random integers and calculate their aggregate sum across multiple parallel instances.

Prerequisites:
1. Enable the **Enable Json Support for expressions** setting in **Account/Organization/Project Settings** -> **Default Settings** -> **Pipeline**.
2. Install the jq library.

The example consists of two steps: the first generates random integers, and the second calculates their aggregate sum.

**Step 1:**

This step uses the built-in variable in Bash `$RANDOM` that generates a random integer, here it generates a random integer between 1 and 100 and stores it in the variable `random_number`. Use this variable as an **output variable** that can be referenced in other step as well.

Step 1 YAML example

**Step 2:** Use and jq to extract those values and add them together.

Step 2 YAML example

The pipeline execution output shows the aggregate sum of all random numbers generated across the matrix iterations. Each matrix instance generates a random number, and the second step collects and sums them using jq.
* * *

## Next stepsDirect link to heading(next-steps)
- [Looping strategies](../../../../harness-ai/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md): Understand how matrix, parallelism, and repeat strategies work and when to use each.
- [Looping strategy best practices](../../../../harness-ai/use-harness-platform/pipelines/looping-strategies/best-practices-for-looping-strategies.md): Plan resource usage and avoid common pitfalls when implementing matrix strategies.
- [Run stages in parallel](../../../../harness-ai/use-harness-platform/pipelines/looping-strategies/run-stages-in-parallel.md): Run multiple stages at the same time without using looping strategies.

| [Previous Best practices for looping strategies](../../../../harness-ai/use-harness-platform/pipelines/looping-strategies/best-practices-for-looping-strategies.md) | [Next Run stages in parallel](../../../../harness-ai/use-harness-platform/pipelines/looping-strategies/run-stages-in-parallel.md) |

Last updated 26 days ago

Was this helpful?
```
listOfString=["a", "b", "c"]
for(String s: listOfString) {
	//run the stage
}
```
```
stage:
 matrix:
  listOfString: ["a", "b", "c"]
```
```
for(String s: listA) {
	for(String s1: listB) {
	 stdout(s) // it would print the value of element being iterated on in listA
	 stdout(s1) // it would print the value of element being iterated on in listB
	}
}
```
```
stage:
 matrix:
  listA: ["a", "b", "c"]
  listB: ["some", "random", "list"]
```
```
matrix:
 TAG: [ "value1", "value2", "value3" ] ## Supply a user-specified tag and a comma-separated list of values.
 maxConcurrency: 3 ## Optional but recommended. Specify the maximum number of instances that can run concurrently.
```
```
matrix:
 jdk: [ "18", "17", "16", "15", "14", "13", "12", "11", "10", "9" ]
 maxConcurrency: 2
```
```
repeat:
 items: [ "18", "17", "16", "15", "14", "13", "12", "11", "10", "9" ] ## 'items' is required. Provide a comma-separated list of values.
 maxConcurrency: 2 ## Optional but recommended. Specify the maximum number of instances that can run concurrently.
```
```
matrix:
 browser: [chrome, safari, firefox]
 os: [macos, windows, linux]
 maxConcurrency: 3
```
```
matrix:
 service: [svc1, svc2, svc3] ## First dimension.
 environment: [env1, env2] ## Second dimension.
 exclude: ## Specify combinations to ignore or skip.
  - service: svc1
   environment: env1
 maxConcurrency: 2 ## Optional but recommended. Specify the maximum number of instances that can run concurrently.
```
```
matrix:
 TAG: <+input>
```
```bash
pipeline:
 name: MatrixAxisAsRuntimeInput
 identifier: MatrixAxisAsRuntimeInput
 tags: {}
 stages:
  - stage:
    name: exampleStage
    identifier: exampleStage
    description: ""
    type: Custom
    spec:
     execution:
      steps:
       - step:
         type: ShellScript
         name: Shell Script_1
         identifier: ShellScript_1
         spec:
          shell: Bash
          onDelegate: true
          source:
           type: Inline
           spec:
            script: echo "Hello world!"
          environmentVariables: []
          outputVariables: []
         timeout: 10m
         failureStrategies: []
         strategy:
          matrix:
           goVersion: <+input>
```
```
pipeline:
 identifier: MatrixExamples
 stages:
  - stage:
    identifier: exampleStage
    type: Custom
    spec:
     execution:
      steps:
       - step:
         identifier: ShellScript_1
         type: ShellScript
         strategy:
          matrix:
           goVersion:
            - 1.1.0
            - 1.1.1
```
```
 strategy:
  matrix:
   image: <+input>
   version: <+input>
   tags:
    - "harness"
    - "core"
   maxConcurrency: 3
```
```bash
pipeline:
 name: MatrixAxisAsRuntimeInput
 identifier: MatrixAxisAsRuntimeInput
 tags: {}
 stages:
  - stage:
    name: exampleStage
    identifier: exampleStage
    description: ""
    type: Custom
    spec:
     execution:
      steps:
       - step:
         type: ShellScript
         name: Shell Script_1
         identifier: ShellScript_1
         spec:
          shell: Bash
          onDelegate: true
          source:
           type: Inline
           spec:
            script: echo "Hello world!"
          environmentVariables: []
          outputVariables: []
         timeout: 10m
         failureStrategies: []
         strategy:
          matrix:
           image: <+input>
           version: <+input>
           tags:
            - "harness"
            - "core"
```
```
pipeline:
 identifier: MatrixExamples
 stages:
  - stage:
    identifier: exampleStage
    type: Custom
    spec:
     execution:
      steps:
       - step:
         identifier: ShellScript_1
         type: ShellScript
         strategy:
          matrix:
           image:
            - nginx
            - ingress
           version:
            - latest
            - 1.2.0
```
```bash
pipeline:
 name: MatrixAsRuntimeInput
 identifier: MatrixAsRuntimeInput
 tags: {}
 stages:
  - stage:
    name: exampleStage
    identifier: exampleStage
    description: ""
    type: Custom
    spec:
     execution:
      steps:
       - step:
         type: ShellScript
         name: Shell Script_1
         identifier: ShellScript_1
         spec:
          shell: Bash
          onDelegate: true
          source:
           type: Inline
           spec:
            script: echo "Hello world!, my name is <+matrix.name>"
          environmentVariables: []
          outputVariables: []
         timeout: 10m
         failureStrategies: []
         strategy:
          matrix: <+input>
    tags: {}
```
```
pipeline:
 identifier: MatrixExamples
 stages:
  - stage:
    identifier: exampleStage
    type: Custom
    spec:
     execution:
      steps:
       - step:
         identifier: ShellScript_1
         type: ShellScript
         strategy:
          matrix:
           image:
            - nginx
            - ingress
           version:
            - 10
            - 11
            - 12
           exclude:
            - image: nginx
             version: 12
```
```
pipeline:
 name: RepeatJiraTickets
 identifier: RepeatJiraTickets
 projectIdentifier: <YOUR_PROJECT_ID>
 orgIdentifier: default
 tags: {}
 stages:
  - stage:
    name: approval1
    identifier: approval1
    description: ""
    type: Approval
    spec:
     execution:
      steps:
       - step:
         type: JiraApproval
         name: Jira Approval_1
         identifier: JiraApproval_1
         spec:
          connectorRef: abc
          issueKey: <+matrix.jiraTicket>
          approvalCriteria:
           type: KeyValues
           spec:
            matchAnyCondition: true
            conditions:
             - key: Status
              operator: equals
              value: Done
          rejectionCriteria:
           type: KeyValues
           spec:
            matchAnyCondition: true
            conditions: []
         timeout: 1d
         failureStrategies: []
         strategy:
          matrix:
           jiraTicket: <+<+pipeline.variables.jiraTickets>.split(',')>
    tags: {}
 variables:
  - name: jiraTickets
   type: String
   description: ""
   value: <+input>
```
```
pipeline:
 identifier: RepeatJiraTickets
 variables:
  - name: jiraTickets
   type: String
   value: cd-1,cd-2,cd-3 ## Jira issue numbers provided at runtime.
```
```
 strategy:
  matrix:
    payload: [<+trigger.payload.user.username>, <+trigger.prNumber>]
```
```bash
pipeline:
 name: matrix_split
 identifier: matrix_split
 projectIdentifier: <YOUR_PROJECT_ID>
 orgIdentifier: default
 tags: {}
 stages:
  - stage:
    name: s2
    identifier: s2
    description: ""
    type: Custom
    spec:
     execution:
      steps:
       - step:
         type: ShellScript
         name: Shell Script_1
         identifier: ShellScript_1
         spec:
          shell: Bash
          onDelegate: true
          source:
           type: Inline
           spec:
            script: |-
             echo <+matrix.service.name>
             echo <+matrix.service.version>
             echo <+json.list("a", <+pipeline.variables.services>)>
          environmentVariables: []
          outputVariables: []
         timeout: 10m
    tags: {}
    strategy:
     matrix:
      service: <+json.list("a", <+pipeline.variables.services>)>
 variables:
  - name: services
   type: String
   description: ""
   value: "{\"a\":[ { \"name\": \"svc1\", \"version\": \"<+pipeline.variables.version>\" }, { \"name\": \"svc2\", \"version\": \"1.0.2\" }, { \"name\": \"svc3\", \"version\": \"1.0.1\" } ]}"
  - name: version
   type: String
   value: "1.0.0"
```
```
matrix:
 env:
  - qa
  - latest
  - prod
  - stage
```
```php
t='<+json.format(<+pipeline.stages.cs1>)>'

echo $t | jq '.stepInputs.strategyConfig.matrixConfig.axes | map_values(.axisValue[0])'
```
```
{
 "env": "qa"
}
```
```
matrix:
 env:
  - qa
  - latest
  - prod
  - stage
 service:
  - platform
  - pipeline
```
```
{
 "service": "platform",
 "env": "qa"
}
```
```php
pipeline:
 name:
 identifier: project
 projectIdentifier: project
 orgIdentifier: default
 tags: {}
 stages:
  - stage:
    name: cs1
    identifier: cs1
    description: ""
    type: Custom
    spec:
     execution:
      steps:
       - step:
         type: ShellScript
         name: ShellScript_1
         identifier: ShellScript_1
         spec:
          shell: Bash
          executionTarget: {}
          source:
           type: Inline
           spec:
            script: random_number=$((1 + $RANDOM % 100))
          environmentVariables: []
          outputVariables:
           - name: random_num
            type: String
            value: random_number
         timeout: 10m
         strategy:
          matrix:
           groups:
            - name: firstGroup
            - name: secondGroup
            - name: thirdGroup
```
```bash
       - step:
         type: ShellScript
         name: ShellScript_2
         identifier: ShellScript_2
         spec:
          shell: Bash
          executionTarget: {}
          source:
           type: Inline
           spec:
            script: |-
             t='<+json.format(<+pipeline.stages.cs1.spec.execution.steps.ShellScript_1>)>'

             echo $t | jq 'to_entries | map(select(.key | startswith("ShellScript_"))) | .[].value.outcome.output.outputVariables.random_num' | jq -s 'map(tonumber) | add'
          environmentVariables: []
          outputVariables: []
         timeout: 10m
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic provides examples and patterns for matrix strategies in Harness pipelines. Matrix strategies allow you to run stages or steps multiple times with different combinations of inputs, such as testing an application across multiple browsers and operating systems, or deploying multiple services to multiple environments.

Go to [Looping strategies](../../../../harness-ai/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md) to understand how matrix strategies work and how to configure them.