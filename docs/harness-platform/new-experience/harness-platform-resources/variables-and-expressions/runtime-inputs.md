---
title: "Rule to check if any value in the input contains the secret substring"
path: /harness-platform/new-experience/harness-platform-resources/variables-and-expressions/runtime-inputs.md
depth: 4
in_degree: 16
out_degree: 9
images_b64: 0
---
# Rule to check if any value in the input contains the secret substring
has_secret_value {
walk(input, [_, value])
is_string(value)
contains(value, "<+secrets.getValue")
not contains(value,"<+secrets.getValue(\"account.")
}

# Main denial rule
deny[msg] {
has_secret_value
msg := "Found potentially sensitive value containing 'secret.getValues' in the input"
}
```
---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

For most settings in Harness pipelines, you can use fixed values, runtime inputs, or expressions. These options are also sometimes available for other entities, such as connectors and triggers. We can also explicitly export variables as [Harness Secrets](../../../../open-source/use-harness-open-source/pipelines-1/secrets.md) if you are transmitting sensitive information across steps.

In the Pipeline Studio's Visual Editor, you can use the **Value type selector** to select **Fixed Values**, **Runtime Input**, or **Expression**.

The option is especially useful, because it enables suggestions for built-in expressions as you type.

In free-text fields, such as **Command**, you can directly enter values using the appropriate syntax, such as `<+input>` for , without changing the value type.

When writing pipelines in YAML, enter the value using the appropriate syntax. For example:
- For fixed values, enter the value directly.
- For runtime input, enter `<+input>`.
- For expressions, enter the expression, such as `<+secrets.getValue("somesecret")>`.

When you type `<+`, Harness provides suggestions for built-in as you type.

### Fixed valuesDirect link to heading(fixed-values)

Fixed Values are values that you define when you configure a setting. These values don't change at runtime.

Use fixed values for settings you don't need to change based on the build context, other steps, or runtime operations. For example, you could use a fixed value for your pipeline's [codebase configuration](../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md) so that the pipeline always uses the same code repo connector and branch.

### Runtime inputsDirect link to heading(runtime-inputs)

Runtime input provides a placeholder with the expectation that you'll define this value at runtime. For example, if you set the Kubernetes cluster **Namespace** setting to runtime input \(`<+input>`\), you'll need to provide the **Namespace** value when you run the pipeline.

You can customize runtime inputs to have specific allowed values, default values, multi-selection, and more.

For more information, go to [Use runtime input](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/runtime-input-usage.md).

### ExpressionsDirect link to heading(expressions)

Use Harness expressions to reference input, output, and execution variables. These variables represent settings, metadata, and other values that exist in the pipeline before and during execution. These can include environment variables, secrets, [entity identifiers](../../../../harness-platform/new-experience/harness-platform-resources/references/entity-identifier-reference.md), [user-defined variables](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/add-a-variable.md), and more.

At pipeline runtime, Harness replaces the expression with the resolved value.

In the Pipeline Studio's Visual Editor, you can use the **Value type selector** to select **Expression**.

Harness provides suggestions for built-in expressions as you type. You can manually trigger the suggestions by placing your cursor after `<+` and pressing `ctrl + space`. These suggestions don't represent all possible expressions.

In free-text fields, such as **Command**, you can directly enter values using the appropriate syntax without changing the value type.

You can continue typing or select the expression from the list of suggestions.

When writing pipelines in YAML, enter the expression using the appropriate syntax.

When you type `<+`, Harness provides suggestions for built-in expressions as you type. You can manually trigger the suggestions by placing your cursor after `<+` and pressing `ctrl + space`. These suggestions don't represent all possible expressions.

**IMPORTANT NOTE**

Variables and expressions can be used in pipelines to accept inputs at runtime. We recommend using them cautiously, as runtime input variables are accessible to anyone with permission to run the pipeline.

For example, using secret expressions in pipeline inputs at runtime can expose sensitive values to any user with permission to execute the pipeline.

To prevent such scenarios, use OPA policies like the one below. These policies block the use of secrets as input expressions at runtime. You can also create custom policies to further secure your pipeline builds.

For more information, go to:
- [Use Harness expressions](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/harness-variables.md)
- [Write expressions using any JSON parser tool](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/expression-v2.md)
- [Use Java string methods](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/expressions-java-methods.md)
- [Define variables](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/add-a-variable.md)

| [Previous Variables & Expressions](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions.md) | [Next Use runtime input](../../../../harness-platform/new-experience/harness-platform-resources/variables-and-expressions/runtime-input-usage.md) |

Last updated 1 month ago

Was this helpful?
```
package policy