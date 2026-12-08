---
title: "default-values-and-overrides"
path: /release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/variables/default-values-and-overrides.md
depth: 4
in_degree: 3
out_degree: 3
images_b64: 0
---
### What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to use to reduce the information you provide on repeated executions.
- How to apply to adjust inputs for a specific execution.
- How to review an of a standard run and an exception run for the same process.
* * *

### Default valuesDirect link to heading(default-values)

Variables can carry a default value that is used when no specific value is provided during execution. If you execute a release multiple times, such as on a weekly schedule, defaults significantly reduce the amount of data you must enter.

This makes the release process more efficient and reduces the risk of errors caused by missing or incorrect inputs.

Default values work particularly well for values that remain consistent across most executions but occasionally need to change. By providing sensible defaults, you create a smoother experience for users while still maintaining the flexibility to customize when needed.

### OverridesDirect link to heading(overrides)

When you pre-execute or execute a release, you can override defaults if a different value is required for that specific run. This override mechanism allows you to handle exceptions without modifying the process definition, making it easy to adapt to special circumstances while keeping the standard configuration intact.

Overrides are particularly useful when you need to use a different build target, change a rollout strategy, or adjust any other configuration for a one-time execution.

The system respects these overrides and uses them instead of the default values for that specific release execution.

### ExampleDirect link to heading(example)

If a process uses three global variables as the minimum required inputs, you have flexibility in how you handle them. For standard runs, you can keep the default values that were defined in the process, allowing the release to execute with minimal user input.

For an exception run that requires different behavior, such as a different build target or rollout strategy, you can override one or more values to customize that specific execution without affecting the process definition or future runs.

### Best practicesDirect link to heading(best-practices)

**Sensible defaults**

Provide sensible defaults that work for common use cases. These defaults should be safe values that will not cause issues if used as-is. Document them clearly so you understand their configured values.

Make sure these defaults are easy to override when needed, so you are not locked into default behavior when your situation requires something different.

**Clear overrides**

Make overrides explicit and clear, so it is obvious when a default value has been overridden. Document overrides where possible, especially in team environments where multiple people might be working with the same release process.

This documentation helps others understand why a particular value was changed and what the override accomplishes.

### Related topicsDirect link to heading(related-topics)

Go to the following topics to review related concepts:
- [Inputs and Variables Overview](../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/overview.md)
- [Variable Mapping](../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/variables/variable-mapping.md)
- [Global Variables](../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/variables/variable-types/global-variables.md)

| [Previous Variable Mapping](../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/variables/variable-mapping.md) | [Next Variable Types](../../../../release-orchestration/use-release-orchestration/release-orchestration-inputs-variables/variables/variable-types.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Default values make it easier to execute the same process repeatedly by reducing the amount of information you need to provide each time.

Overrides let you adjust inputs for a specific execution without changing the process structure, giving you flexibility to handle exceptions and special cases while maintaining a consistent base configuration.