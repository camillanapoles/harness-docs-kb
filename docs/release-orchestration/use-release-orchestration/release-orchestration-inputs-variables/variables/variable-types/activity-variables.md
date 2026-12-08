---
title: "activity-variables"
path: /release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/variables/variable-types/activity-variables.md
depth: 5
in_degree: 5
out_degree: 8
images_b64: 0
---
### What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)

By the end of this topic, you will be able to:
- Explain and compare .
- Use the for activity inputs and outputs.
- Review , , and .
- Understand and .
- Apply for activity variables.

### What are activity variables?Direct link to heading(what-are-activity-variables)

Activity variables are scoped to the activity where they are defined, making them available only within that specific activity instance. They can inherit values from phase or global variables if those values are not overridden at the activity level.

Each activity can have its own unique configuration, even when multiple activities use the same template. This makes activity variables the most specific variable scope available, providing the narrowest scope in the variable hierarchy.

### Activity inputs vs activity outputsDirect link to heading(activity-inputs-vs-activity-outputs)

Activities work with two types of variables:

**Activity inputs**

Activity inputs are values that the activity receives from external sources \(such as process inputs, global variables, or phase variables\). These inputs are then mapped to pipeline variables for automated activities.

**Example**:

The expression `<+activityInput.DEPLOYMENT_VERSION>` references the activity's input and passes it to the pipeline.

An activity input can also reference a global or phase variable directly, instead of mapping it through the UI:

Go to to view more examples.

**Activity outputs**

Activity outputs are values that the activity captures from pipeline execution and makes available to other activities. These allow data to flow from one activity to subsequent activities.

This captures the `VERSION` output variable from the pipeline and makes it available as `BUILD_VERSION` to other activities.

Activity outputs enable dynamic workflows in which values generated in earlier activities \(such as version numbers or artifact URLs\) flow automatically to later activities. Go to [Passing Activity Outputs](../../../../../release-orchestration/troubleshooting-and-resources/release-orchestration-use-cases/passing-activity-outputs.md) to see a complete example.
* * *

### Expression syntaxDirect link to heading(expression-syntax)

Use these expressions to reference activity inputs and outputs:

**Activity input expression**

Reference an activity input within the activity's pipeline mapping:

**Example**: `<+activityInput.environment>` references the activity's `environment` input.

**Activity output expression**

Reference an activity output in the process input to pass values to other activities:

**Example**: `<+process.phase1.activityA.output.pipelineName>` references the `pipelineName` output from `activityA` in `phase1`.

Go to [Supported Expressions](../../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/supported-expressions.md) for the complete expression reference.
* * *

### ExamplesDirect link to heading(examples)

Activity variables are useful for configuration that is specific to a single activity's execution. Common examples include the image tag or artifact ID to deploy, the Jira project or issue type to be updated for a release, or the Slack channel to notify for this activity only.

A feature flag name that identifies the functionality it enables is another common use case.

### FeaturesDirect link to heading(features)

Each activity variable supports default and static values. When a variable is created, default values can be assigned to the variable. When a default value is assigned to the variable, the activity always gets executed with that value. When the value needs to be overridden, you can provide it at runtime.

### UsageDirect link to heading(usage)

Activity variables allow you to customize the behavior of a reusable activity template per phase or per release. This means you can use the same activity template multiple times with different configurations, tailoring each instance to its specific context.

They also let you override default values defined in the template when needed, providing flexibility to adapt to different execution scenarios without modifying the underlying template.

### Defaults and overridesDirect link to heading(defaults-and-overrides)

Activity variables can have default values assigned when they are created, which provides a baseline configuration for the activity. These defaults ensure the activity can execute successfully even if no specific values are provided during release execution.

You can override them at runtime as needed, allowing you to adapt to different scenarios or requirements without changing the activity definition.

**Variable resolution**

The system resolves variables in this order: activity variables, then phase variables, then global variables, and finally process defaults.

### Variable isolationDirect link to heading(variable-isolation)

**Activity isolation**

Variables are isolated per activity. Activity A has its own variables, and Activity B has its own variables. Variables are not shared between activities, providing clear boundaries for variable scope.

### Best practicesDirect link to heading(best-practices)

**Appropriate scope**

Use activity variables for a variable needed only within an activity, for activity-specific configuration or isolated activity logic, or for activity-specific defaults.

**Clear naming**

Use descriptive names that make it clear what the variable represents. For example, use `service_deployment_port` rather than a generic name like `port`.

### TroubleshootingDirect link to heading(troubleshooting)

If something goes wrong, these pages cover the most likely causes:
- Go to [Variable Mapping Errors](../../../../../release-orchestration/troubleshooting-and-resources/release-orchestration-troubleshooting/variable-mapping-errors.md) to fix inputs that do not map to pipeline variables.
- Go to [Troubleshooting Activity Outputs and Input Mapping](../../../../../release-orchestration/troubleshooting-and-resources/release-orchestration-troubleshooting/activity-output-troubleshooting.md) to fix outputs that do not reach later activities.

### Next stepsDirect link to heading(related-topics)

Go to the following topics to review related concepts:
- [Inputs and Variables Overview](../../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/overview.md)
- [Global Variables](../../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/variables/variable-types/global-variables.md)
- [Phase Variables](../../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/variables/variable-types/phase-variables.md)
- [Variable Mapping](../../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/variables/variable-mapping.md)

| [Previous Phase Variables](../../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/variables/variable-types/phase-variables.md) | [Next Execution](../../../../../release-orchestration/use-release-orchestration/release-orchestration-execution.md) |

Last updated 1 month ago

Was this helpful?
```typescript
activity:
 inputs:
  DEPLOYMENT_VERSION:
   type: string
   default: "v1.0.0"
 pipeline:
  inputSet:
   variables:
    - name: version
     value: <+activityInput.DEPLOYMENT_VERSION>
```
```
activity:
 inputs:
  DEPLOYMENT_VERSION: <+releaseInput.global.deployment_version>
```
```
activity:
 outputs:
  BUILD_VERSION: <+pipeline.stages.build.spec.execution.steps.version_step.output.outputVariables.VERSION>
```
```
<+activityInput.<name>>
```
```html
<+process.<phaseId>.<activityId>.output.<name>>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Activity variables are inputs that are specific to a particular activity instance. They provide the most granular configuration within the variable hierarchy, allowing you to customize individual activities without affecting others.

This isolation makes them ideal for settings that are unique to a single activity's execution, such as deployment targets, notification channels, or activity-specific feature flags.