---
title: "policy-as-code-for-environments"
path: /harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/policy-as-code-for-environments.md
depth: 5
in_degree: 3
out_degree: 7
images_b64: 0
---
### PrerequisitesDirect link to heading(prerequisites)

Review the following before you create a policy for environments.
- [Harness Governance Overview](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-overview.md)
- [Harness Governance Quickstart](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-quickstart.md)
- Policies use the OPA authoring language Rego. To learn the syntax, review [OPA Policy Authoring](https://academy.styra.com/courses/opa-rego).

### Step 1: Add a policyDirect link to heading(step-1-add-a-policy)

Create the policy in Policy Management before you add it to a policy set.
1. In Harness, go to **Account Settings** → **Policies** → **New Policy**.
2. Enter a **Name** for your policy and click **Apply**.
3. Add your Rego policy in the editor.
You can write your own Rego policy or use a sample from the **Library** panel. Select the **Library** tab, choose **Entity: Environment** from the dropdown, and pick one of the built-in samples:
Harness ships a sample policy for environments:
  - **Environment – Block prod environment type and empty variable description:** Prevents creating a production environment that has an empty variable description.
Below is an example Rego policy you can use as a starting point.

**Block production environment type and empty variable descriptions**
1. Click **Save**.

### Step 2: Add the policy to a policy setDirect link to heading(step-2-add-the-policy-to-a-policy-set)

After creating your policy, add it to a Policy Set before it can be enforced on environments.
1. Go to **Policies** → **Policy Sets** → **New Policy Set**.
2. Enter a **Name** and optional **Description** for the Policy Set.
3. In **Entity type**, select **Environment**.
4. In **On what event should the Policy Set be evaluated**, select **On Save**.
5. Click **Continue**.
Existing environments are not automatically evaluated against new policies. Policies are applied only when an environment is saved \(created or updated\).
6. In **Policy evaluation criteria**, click **Add Policy**.
7. In the **Select Policy** dialog, choose the scope \(**Project**, **Org**, or **Account**\) and select the policy you created.
8. Select the severity and action for policy violations:
  - **Warn & continue**: a warning is displayed if the policy is not met, but the environment is saved and you can proceed.
  - **Error and exit**: an error is displayed and the environment is not saved if the policy is not met.
9. Click **Apply**, then click **Finish**.
10. The Policy Set is automatically set to **Enforced**. To disable enforcement, toggle off the **Enforced** button.

### Step 3: Apply the policy to an environmentDirect link to heading(step-3-apply-the-policy-to-an-environment)

After creating and enforcing your Policy Set, it is automatically evaluated whenever an environment is saved.
1. Go to **Deployments** → **Environments** → **New Environment** \(or edit an existing environment\).
2. Configure the environment and click **Save**.
3. Based on your selection in the Policy Evaluation criteria:
  - If the environment meets the policy, it is saved successfully.
  - If the environment violates the policy and the severity is **Warn & continue**, it is saved with a warning.
  - If the environment violates the policy and the severity is **Error and exit**, the save is blocked and an error is displayed.

### OnSave enforcement for Git-backed environmentsDirect link to heading(onsave-enforcement-for-git-backed-environments)

When an environment is stored in Git, commits made directly to the Git repository bypass the Harness UI save flow. Harness now evaluates **onSave** policies when a Git-backed environment changes via a webhook, and surfaces the result on the environment detail page. An **Environment Validation Failed** badge appears in the environment header when the latest commit violates an **onSave** policy. If a pipeline execution references this environment, Harness fails the execution when the environment is resolved.

Go to [Enforce onSave policies on Git entities](../../../../../harness-platform/use-harness-platform/governance/policy-as-code/enforce-policies-on-git-backed-entities.md) to understand how this enforcement works across all Git-backed entity types.

### See alsoDirect link to heading(see-also)

These related pages cover the broader governance framework and additional policy examples.
- [Harness Governance Overview](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-overview.md)
- [Policy Samples](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/sample-policy-use-case.md)

### Next stepsDirect link to heading(next-steps)
- Apply the same policy-as-code approach to other Git-backed entity types by reviewing [Enforce onSave policies on Git entities](../../../../../harness-platform/use-harness-platform/governance/policy-as-code/enforce-policies-on-git-backed-entities.md).
- Build additional policies from the samples in [Policy Samples](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/sample-policy-use-case.md).

| [Previous Policy as Code for Services](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/policy-as-code-for-services.md) | [Next Policy as Code for Infrastructure](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/policy-as-code-for-infrastructure.md) |

Last updated 1 month ago

Was this helpful?
```go
package environment

deny[msg] {
 input.environmentEntity.type == "Production"
 msg := "Production type environment is not allowed"
}

deny[msg] {
 input.environmentEntity.variables[_].description == ""
 msg := "Variable description is required but not provided"
}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness provides governance using Open Policy Agent \(OPA\), Policy Management, and Rego policies.

You can create a policy and apply it to all [environments](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/environments/create-environments.md) in your Account, Org, or Project. The policy is evaluated on environment-level events:
- **On Save**: evaluated when an environment is created or updated.

To get started, review the [Harness Governance Quickstart](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-quickstart.md).