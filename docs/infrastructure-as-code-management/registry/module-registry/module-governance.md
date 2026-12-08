---
title: "Collect all module calls in a TF Plan"
path: /infrastructure-as-code-management/registry/module-registry/module-governance.md
depth: 3
in_degree: 3
out_degree: 6
images_b64: 0
---
# Collect all module calls in a TF Plan
module_calls[call] {
walk(input.configuration.root_module, [p, v])
p[count(p)-1] == "module_calls"
mc := v[_]
call := mc
}
```
```
# Check if an array contains an element
contains(arr, elem) {
arr[_] = elem
}
```
```
deny[msg] {
call := module_calls[_]

not startswith(call.source, "../")
not startswith(call.source, "./")
not startswith(call.source, "app.harness.io/")
not startswith(call.source, "terraform-aws-modules/")

msg := sprintf(
"Module source %q is not allowed",
[call.source],
)
}
```
```
deny[msg] {
allowed_versions := ["2.2.0", "2.3.0"]

call := module_calls[_]

call.source == "terraform-aws-modules/kms/aws"

not contains(allowed_versions, call.version_constraint)

msg := sprintf(
"Module %s version %s is not allowed, must be one of: %s",
[call.source, call.version_constraint, allowed_versions],
)
}
```
```
deny[msg] {
disallowed_types := ["aws_instance"]

r = input.planned_values.root_module.resources[_]

contains(disallowed_types, r.type)

msg := sprintf(
"Resource of type %s is not allowed outside a module",
[r.type],
)
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

With Harness Infrastructure as Code and OPA policies, you can govern which modules and versions are used in IaCM workspaces. Policies are evaluated when Harness evaluates the workspace configuration, allowing you to enforce rules rather than relying on conventions.

You can create policies to:
- Allow or block specific module sources.
- Allow specific versions of a module.
- Require sensitive resource types to be provisioned through approved modules.

**GOVERNANCE AND VERSION LIFECYCLE ARE SEPARATE**

Governance policies control which modules and versions workspaces can use. Version lifecycle management identifies the current or preferred versions of a module. You can use either feature independently.
* * *

## What you will learnDirect link to heading(what-you-will-learn)

By the end of this page, you will understand:
- **Policy evaluation**: How OPA policies are evaluated against IaCM workspace configurations when Harness resolves module calls.
- **Common governance patterns**: How to write Rego policies that allow or deny specific module sources, version constraints, and resource types.
- **Applying policies**: How to create and attach OPA policies to IaCM workspaces using the Harness policy workflow.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Policy Management permission**: You need the **Manage** permission on Policies in Harness to create and attach OPA policies. Go to [RBAC in Harness](../../../harness-platform/use-harness-platform/platform-access-control.md) to configure roles.
- **IaCM workspace**: Policies are evaluated on workspaces that reference modules. Go to [Register a Module](../../../infrastructure-as-code-management/registry/module-registry/module-registry.md) to add a module to the registry first.
* * *

## Governance rules at a glanceDirect link to heading(governance-rules-at-a-glance)

Governance rule

Use it to

Allow specific modules

Restrict which module sources teams can use.

Allow specific module versions

Restrict a module to approved versions.

Require resources to come from modules

Prevent sensitive resource types from being declared directly in a workspace.

To govern module usage, create OPA policies that inspect the module calls and resources in the workspace configuration and deny configurations that do not meet your requirements. The examples below show common governance patterns.
* * *

## Common policy helpersDirect link to heading(common-policy-helpers)

The examples use the following helper functions to find module calls and check whether a value appears in an allowed list.
* * *

## Allow specific modulesDirect link to heading(allow-specific-modules)

Use this policy when you want to restrict module sources to an approved set of registries, repositories, or local paths.

A registered Harness module uses an `app.harness.io/<account-id>/<module-name>/<provider>` source address.
* * *

## Allow specific module versionsDirect link to heading(allow-specific-module-versions)

Use this policy when you want to restrict a module to a set of approved versions. The policy compares the module's declared version constraint against an allowlist of approved versions.
* * *

## Require resources to come from modulesDirect link to heading(require-resources-to-come-from-modules)

Use this policy when certain resource types must only be provisioned through approved modules. This policy checks resources directly declared in the workspace's root module.
* * *

## Apply OPA policiesDirect link to heading(apply-opa-policies)

Create and attach these policies using the Harness OPA policy workflow. Once attached to an IaCM workspace, the policy evaluates the workspace configuration during policy evaluation. If a configuration violates the policy, the policy returns a `deny` message and the configuration fails policy evaluation.

Go to [Policy and Governance](../../../infrastructure-as-code-management/platform/policy-and-governance.md) to create and apply OPA policies across IaCM.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Manage Version Lifecycle](../../../infrastructure-as-code-management/registry/module-registry/module-version-lifecycle-management.md) to understand how lifecycle status differs from governance.
- Go to [Policy and Governance](../../../infrastructure-as-code-management/platform/policy-and-governance.md) to learn how to create and apply OPA policies across IaCM.
- Go to [Explore and Use a Module](../../../infrastructure-as-code-management/registry/module-registry/registered-module-settings.md) to review module source addresses and version references.

| [Previous Manage Version Lifecycle](../../../infrastructure-as-code-management/registry/module-registry/module-version-lifecycle-management.md) | [Next Provider Registry](../../../infrastructure-as-code-management/registry/provider-registry.md) |

Last updated 1 month ago

Was this helpful?
```