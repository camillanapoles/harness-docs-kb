---
title: "opa-policies"
path: /infrastructure-as-code-management/use-iacm/configuration-management/opa-policies.md
depth: 3
in_degree: 2
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- **Policy model:** How Harness OPA policies apply to the pipelines that run Ansible.
- **Example policies:** Rego that requires approvals, restricts inventories, and enforces timeouts on the `IACMAnsiblePlugin` step.
- **Enforcement:** Attach a policy set to pipelines so violations warn or block on save or run.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **An Ansible pipeline:** A pipeline with an IACM stage that runs the `IACMAnsiblePlugin` step. Go to to create one.
- **Policy As Code concepts:** Familiarity with policies, policy sets, and Rego. Go to [Harness Policy As Code overview](../../../harness-platform/use-harness-platform/governance/policy-as-code/harness-governance-overview.md) to review the model.
- **Governance permissions:** You need **View**, **Create/Edit** permissions for Policies and Policy Sets. To get these, an administrator must assign you a role that includes them. Go to [RBAC in Harness](../../../harness-platform/use-harness-platform/platform-access-control.md) to review roles.
* * *

### How policies apply to Ansible pipelinesDirect link to heading(how-policies-apply-to-ansible-pipelines)

Pipeline policies evaluate the pipeline definition as JSON. The Ansible-relevant fields sit on the IACM stage: `stage.spec.playbooks` and `stage.spec.inventories` name what runs and where, and `stage.spec.execution.steps` contains the `IACMAnsiblePlugin` step with its `command` and `timeout`. Your Rego rules match on those fields and return `deny` messages when the pipeline violates them.

Policies attach to the **Pipeline** entity through a policy set, with evaluation **On Save**, **On Run**, or both. On Save blocks non-compliant pipelines from being stored; On Run blocks executions, which also covers pipelines that predate the policy.
* * *

### Write Ansible pipeline policiesDirect link to heading(write-ansible-pipeline-policies)

Create policies in the Harness UI under your project, organization, or account governance settings. Go to [Harness Policy As Code overview](../../../harness-platform/use-harness-platform/governance/policy-as-code/harness-governance-overview.md) for the policy creation workflow. The following examples cover common Ansible governance rules.

#### Require an approval before Ansible runsDirect link to heading(require-an-approval-before-ansible-runs)

This policy denies any IACM stage that runs the Ansible step without a preceding Harness approval step, so configuration changes to hosts always pass a human gate:

#### Restrict pipelines to approved inventoriesDirect link to heading(restrict-pipelines-to-approved-inventories)

This policy keeps playbooks from targeting inventories outside an approved list, for example to stop a test pipeline from running against production hosts:

#### Enforce a timeout on Ansible stepsDirect link to heading(enforce-a-timeout-on-ansible-steps)

This policy denies Ansible steps that do not set an explicit timeout, so a hung playbook cannot hold pipeline infrastructure indefinitely:
* * *

### Attach and enforce the policy setDirect link to heading(attach-and-enforce-the-policy-set)

To enforce the policies, do the following:
1. Create a policy set scoped to the **Pipeline** entity.
2. Add your Ansible policies to the set.
3. Set the evaluation event to **On Run** \(and optionally **On Save**\).
4. Choose the severity per policy: **Warn & continue** surfaces violations without blocking; **Error and exit** blocks the save or execution.

After the set is enforced, a violating pipeline shows the policy evaluation failure with each deny message, and On Run violations stop the execution before the Ansible step starts.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

OPA policy set does not block a non-compliant Ansible pipeline in Harness IaCM

Confirm the policy set is enforced, scoped to the Pipeline entity, and set to evaluate On Run. Warn & continue severity reports violations without blocking; use Error and exit to block.

Rego policy for Harness pipeline does not match the IACMAnsiblePlugin step

Policies evaluate the pipeline YAML as JSON. Check the path input.pipeline.stages\[\_\].stage.spec.execution.steps\[\_\].step.type and confirm the stage type is IACM. Test the policy against your pipeline JSON in the policy editor's testing terminal.
* * *

## Next stepsDirect link to heading(next-steps)

Your Ansible pipelines now run under the same governance controls as the rest of your Harness delivery.
- Go to [OPA policies for workspaces](../../../infrastructure-as-code-management/platform/policy-and-governance/opa-workspace.md) to govern the provisioning side of IaCM.
- Go to [Harness Policy As Code overview](../../../harness-platform/use-harness-platform/governance/policy-as-code/harness-governance-overview.md) to manage policy sets across scopes.
- Go to [Get started with Ansible](../../../infrastructure-as-code-management/use-iacm/configuration-management/get-started.md) to review the pipeline the policies evaluate.

| [Previous Managing Large Ansible Outputs](../../../infrastructure-as-code-management/use-iacm/configuration-management/managing-large-outputs.md) | [Next Example Ansible Use Cases](../../../infrastructure-as-code-management/use-iacm/configuration-management/example-use-cases.md) |

Last updated 1 month ago

Was this helpful?
```go
package pipeline

deny[msg] {
  stage := input.pipeline.stages[_].stage
  stage.type == "IACM"
  step := stage.spec.execution.steps[_].step
  step.type == "IACMAnsiblePlugin"
  not stage_has_approval(stage)
  msg := sprintf("IACM stage '%s' runs Ansible without an approval step", [stage.name])
}

stage_has_approval(stage) {
  step := stage.spec.execution.steps[_].step
  step.type == "HarnessApproval"
}
```
allowed_inventories := {"web_fleet", "staging_inventory"}

deny[msg] {
stage := input.pipeline.stages[_].stage
stage.type == "IACM"
inventory := stage.spec.inventories[_]
not allowed_inventories[inventory]
msg := sprintf("Inventory '%s' is not on the approved list for Ansible pipelines", [inventory])
}
```
deny[msg] {
  stage := input.pipeline.stages[_].stage
  stage.type == "IACM"
  step := stage.spec.execution.steps[_].step
  step.type == "IACMAnsiblePlugin"
  not step.spec.timeout
  msg := sprintf("Ansible step '%s' must set an explicit timeout", [step.name])
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Policy As Code evaluates OPA policies, written in Rego, against your pipeline configuration when a pipeline is saved or run. Because Ansible runs from IaCM pipelines, you can use policies to govern how Ansible executes: require an approval before any playbook runs, restrict which inventories a pipeline may target, or enforce timeouts on every Ansible step.