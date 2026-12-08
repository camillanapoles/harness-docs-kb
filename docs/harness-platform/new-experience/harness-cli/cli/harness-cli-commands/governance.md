---
title: "governance"
path: /harness-platform/new-experience/harness-cli/cli/harness-cli-commands/governance.md
depth: 5
in_degree: 4
out_degree: 6
images_b64: 0
---
## What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this page, you will know how to:
- List, create, update, and delete OPA policies.
- Inspect the Rego source of a policy.
- Group policies into policy sets and control when those sets are evaluated.
- Review recorded policy evaluations.

## Before you beginDirect link to heading(before-you-begin)
- **Harness CLI installed and authenticated:** Go to [Install and upgrade](../../../../../harness-platform/new-experience/harness-cli/cli/overview.md) and [Authenticate](../../../../../harness-platform/new-experience/harness-cli/cli/authenticate-the-harness-cli.md) for setup steps.
- **Scope configured:** Governance resources resolve against the scope in your profile. Pass `--account`, `--org`, or `--project` to override it for a single command.
- **Rego knowledge:** Policies are written in Rego. Go to [Harness Governance](../../../../../harness-platform/use-harness-platform/governance/policy-as-code/harness-governance-overview.md) for the policy model.

### PoliciesDirect link to heading(policies)

A policy is a single Rego module that inspects a resource or pipeline payload and returns violations. A policy on its own does nothing until it belongs to a policy set.

#### List policiesDirect link to heading(list-policies)

#### Get policy detailsDirect link to heading(get-policy-details)

The response includes the Rego source of the policy.

#### Create a policyDirect link to heading(create-a-policy)

Supply the name and the Rego source inline, or pass the whole definition in a YAML file.

#### Update a policyDirect link to heading(update-a-policy)

Update the name, the Rego source, or both.

#### Delete a policyDirect link to heading(delete-a-policy)

### Policy setsDirect link to heading(policy-sets)

A policy set groups policies and binds them to an entity type and an action, which is what makes them run. A set that is not enabled is stored but never evaluated.

#### List and get policy setsDirect link to heading(list-and-get-policy-sets)

#### Create a policy setDirect link to heading(create-a-policy-set)

The `type` field names the entity the set applies to, and `action` names the event that triggers evaluation.

#### Update a policy setDirect link to heading(update-a-policy-set)

Update the name, the enabled state, or the member policies.

#### Delete a policy setDirect link to heading(delete-a-policy-set)

### Policy evaluationsDirect link to heading(policy-evaluations)

Every time Harness evaluates a policy set against a resource it records the result. Use evaluations to audit which policies passed or failed and why.

### TroubleshootingDirect link to heading(troubleshooting)
- **A policy set never evaluates:** Confirm the policy set is enabled, since a disabled set is stored but never evaluated.
- **A policy change does not take effect:** Policy sets evaluate the policies currently bound to them, since updating a policy's Rego source applies immediately to every set that references it. Confirm you updated the correct `policy_id`.
- `create policy`**fails with a Rego syntax error:** Validate the Rego source independently before passing it inline, since the CLI does not lint Rego before submitting it.

### Related conceptsDirect link to heading(related-concepts)
- [Audit](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/audit.md): Review the audit trail for policy changes.
- [Continuous Delivery](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/continuous-delivery.md): Manage the pipelines that policy sets evaluate.
- [Platform](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/platform.md): Manage account resources, connectors, and secrets.

| [Previous GitOps](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/gitops.md) | [Next Audit](../../../../../harness-platform/new-experience/harness-cli/cli/harness-cli-commands/audit.md) |

Last updated 7 days ago

Was this helpful?
```bash
harness list policy
harness list policy --all --format json
harness list policy --columns "name,id,updated"
```
```bash
harness get policy <policy_id>
harness get policy <policy_id> --format json
```
```bash
harness create policy <policy_id> \

 --set name="<policy_name>" \

 --set rego='package main

deny[msg] {
 msg := "<violation_message>"
}'

harness create policy <policy_id> -f <policy_file>.yaml
```
```bash
harness update policy <policy_id> --set name="<policy_name>"
harness update policy <policy_id> -f <policy_file>.yaml
```
```
harness delete policy <policy_id>
```
```bash
harness list policy_set
harness list policy_set --all --format json
harness get policy_set <policy_set_id>
```
```bash
harness create policy_set <policy_set_id> \

 --set name="<policy_set_name>" \

 --set type=pipeline \

 --set action=onrun \

 --set enabled=true
```
```bash
harness update policy_set <policy_set_id> --set name="<policy_set_name>"
harness update policy_set <policy_set_id> --set enabled=false
```
```
harness delete policy_set <policy_set_id>
```
```bash
harness list policy_evaluation
harness list policy_evaluation --all --format json
harness list policy_evaluation --limit 20
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Use the Harness CLI to manage the Governance module, including OPA policies written in Rego, policy sets, and policy evaluation records.

Harness Governance enforces Open Policy Agent \(OPA\) policies across your account. You author policies in Rego, group them into policy sets, and Harness evaluates those sets when a pipeline runs or a resource changes. The CLI lets you manage policies and policy sets as code and review the evaluations that Harness recorded.

This page covers all Governance resources and actions available in the CLI.