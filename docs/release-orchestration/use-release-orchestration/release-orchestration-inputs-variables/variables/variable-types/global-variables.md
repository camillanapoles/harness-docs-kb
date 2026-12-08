---
title: "global-variables"
path: /release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/variables/variable-types/global-variables.md
depth: 5
in_degree: 5
out_degree: 6
images_b64: 0
---
### What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)

By the end of this topic, you will be able to:
- Explain and review and .
- Describe the .
- Understand and .
- Apply for global variables.

### What are global variables?Direct link to heading(what-are-global-variables)

Global variables are process-wide, meaning they are available in all phases and activities throughout the release. They represent the highest scope in the variable hierarchy, providing the broadest reach for configuration values.

Each global variable is unique to its release, allowing you to configure values specific to that release's execution. These variables are configurable and can be set per release, giving you flexibility to customize the release behavior without modifying the underlying process definition.

### ExamplesDirect link to heading(examples)

Global variables work well for values that need to be consistent across the entire release. Common examples include the release version or release name, which typically remains constant throughout all phases.

Account, organization, or project identifiers are good use cases when they need to be referenced across multiple phases. A change request ID that applies to the full release is often defined as a global variable, as is a feature-flag rollout strategy used across multiple phases.

### CharacteristicsDirect link to heading(characteristics)

Global variables have the highest-level scope, making them available everywhere in the release. They are typically stable across the lifecycle of that release execution, meaning their values do not change once the release begins. These variables are evaluated via the shared pipeline expression engine, which provides consistent evaluation behavior across all phases and activities.

### Benefits of variable scopesDirect link to heading(benefits-of-variable-scopes)

Together, the three variable scopes provide complementary capabilities. Activity variables offer fine-grained, per-step configuration for individual activities. Phase variables provide per-phase context, reducing duplication across activities within the same phase.

Global variables provide release-wide context, enabling consistent naming, evidence collection, and cross-release correlations. These variables are stored and resolved by Release Orchestration and the orchestration engine to create the final executable graphs that drive release execution.

### Defaults and overridesDirect link to heading(defaults-and-overrides)

Global variables can have default values assigned when they are created, which provides a baseline configuration for the release. These defaults ensure the release can execute successfully even if no specific values are provided.

You can override these defaults for a specific execution when needed, allowing you to customize the release behavior without modifying the process definition.

### Global variable references in activitiesDirect link to heading(referencing-global-variables-in-activities)

An activity can consume a global variable either by mapping it through the UI or by referencing it directly in the activity's YAML. Go to to view an example.

### Best practicesDirect link to heading(best-practices)

**Meaningful names**

Use descriptive names that clearly indicate what the variable represents and how it is used. For example, use `deployment_timeout` rather than a generic name like `timeout1`.

Good naming makes it easier to understand the variable's purpose and reduces confusion when working with multiple variables.

**Documentation**

Document your global variables thoroughly to help readers understand how to use them correctly. Include the variable's purpose, expected values, default values, and usage examples.

This documentation becomes especially valuable when multiple team members need to work with the same release process.

**Default values**

Provide sensible defaults that work for common use cases. These defaults should be safe values that do not cause issues if used as-is, and they should be well-documented so readers understand what they are getting.

Make sure these defaults are overridable, so you can customize them when a specific use case requires different values.

### TroubleshootingDirect link to heading(troubleshooting)

If something goes wrong, these pages cover the most likely causes:
- Go to [Variable Mapping Errors](../../../../../release-orchestration/troubleshooting-and-resources/release-orchestration-troubleshooting/variable-mapping-errors.md) to fix inputs that do not map to pipeline variables.
- Go to [Troubleshooting Activity Outputs and Input Mapping](../../../../../release-orchestration/troubleshooting-and-resources/release-orchestration-troubleshooting/activity-output-troubleshooting.md) to fix outputs that do not reach later activities.

### Next stepsDirect link to heading(related-topics)

Go to the following topics to review related concepts:
- [Inputs and Variables Overview](../../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/overview.md)
- [Phase Variables](../../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/variables/variable-types/phase-variables.md)
- [Activity Variables](../../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/variables/variable-types/activity-variables.md)
- [Variable Mapping](../../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/variables/variable-mapping.md)

| [Previous Variable Types](../../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/variables/variable-types.md) | [Next Phase Variables](../../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/variables/variable-types/phase-variables.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Global variables are inputs that are defined at the process \(release\) level and shared across all phases and activities. They provide the broadest scope of variables in the hierarchy, making them ideal for configuration that applies to the entire release and needs to be consistent across all phases and activities.