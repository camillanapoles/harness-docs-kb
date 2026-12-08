---
title: "policy"
path: /sast-and-sca/cli/reference/policy.md
depth: 3
in_degree: 4
out_degree: 3
images_b64: 0
---
## UsageDirect link to heading(usage)

To run: `sl policy [command options]`

### Command optionsDirect link to heading(command-options)

**Option**

**Arguments**

**Description**

`assignment`

Manage default policies assigned

`create`

`[default|no-dictionary] [<path-to-policy-file>]`

Create a [custom policy](../../../sast-and-sca/prezero/customization/policies/custom-policies.md)

`info`

`[<policy-label>[:<policy-tag>]]`

Return policy metadata. If you include `--public`, Qwiet will fetch information about the policy from the public domain

`pull`

`<policy-label>[:<policy-tag>] [<path-to-policy-file>]`

Pull a policy from the Qwiet repository

`push`

Push a policy to the Qwiet repository

`validate`

`<path-to-policy>`

Validate the syntax/semantics of a policy

> Please note that `sl policy assignment` accepts additional options.

### Options for sl policy assignmentDirect link to heading(options-for-sl-policy-assignment)

**Parameters**

`list`

List all policy assignments

`remove`

`[--project <project-name>]`

Remove the default policy for your organization or project

`set`

Specify the default policy used by Qwiet AI by Harness; the optional `--project` parameter allows you to set policies on a per-project basis. If the `--project` parameter is missing, Qwiet applies the policy globally to your organization's applications

| [Previous sl ngsast](../../../sast-and-sca/cli/reference/ngsast.md) | [Next sl remediation](../../../sast-and-sca/cli/reference/remediation.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The `policy` command allows you to manage your custom policies.