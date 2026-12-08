---
title: "add-a-governance-policy-step-to-a-service-account"
path: /harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/add-a-governance-policy-step-to-a-service-account.md
depth: 5
in_degree: 3
out_degree: 6
images_b64: 0
---
### Related conceptsDirect link to heading(related-concepts)
- [Harness Governance Overview](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-overview.md)
- [Harness Governance Quickstart](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-quickstart.md)
- [Service Accounts](../../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/add-and-manage-service-account.md)

| [Previous Policy as Code for Security Tests](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/policy-as-code-for-security-tests.md) | [Next Policy as Code for API Keys and Tokens](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/add-policy-as-code-apikey-and-token.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness provides governance using Open Policy Agent \(OPA\), Policy Management, and Rego policies.

You can create a policy and apply it to all [Service Accounts](../../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control/add-and-manage-service-account.md). The policy is evaluated during Service account-level events, such as 'On Save,' which happens when a Service account is created or updated. Go to the [Harness Governance Quickstart](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-quickstart.md) for details.

#### PrerequisitesDirect link to heading(prerequisites)
- [Harness Governance Overview](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-overview.md)
- [Harness Governance Quickstart](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-quickstart.md)
- Policies use the OPA authoring language, Rego. Go to [OPA Policy Authoring](https://academy.styra.com/courses/opa-rego) to learn the syntax.

#### Step 1: Add a policyDirect link to heading(step-1-add-a-policy)

Create a policy in Harness Account Settings:
1. In Harness, go to **Account Settings** → **Policies** → **New Policy**.
2. The **New Policy** settings will appear.
Enter a **Name** for your policy → click **Apply**.
3. Next, add your Rego policy.
For example, add a policy to prevent users from creating a service account with names having "success" in it, like 'pipeline-success' or 'successfuldeploy' and so on.
```
package opaexamplepolicy
deny[msg] {
contains(input.serviceAccount.name, "success")
#input.serviceAccount.name == "word"
msg = sprintf("CONTAINS Service account name '%s' contains the forbidden word 'success'.", [input.serviceAccount.name])
}
```
click **Save**

#### Step 2: Add the policy to a policy setDirect link to heading(step-2-add-the-policy-to-a-policy-set)

After creating your policy, add it to a Policy Set before applying it to your Service Account.
1. In **Policies**, click **Policy Sets** .
2. Click **New Policy Set**, Enter a **Name** and **Description** for the Policy Set.
In **Entity type**, select **Service Account**.
In **On what event should the Policy Set be evaluated**, select **On save.** → **Continue**.
**IMPORTANT**
Existing service accounts are not automatically updated with policies. Policies are applied only when they are created or updated.

#### Step 3: Select policy evaluation criteriaDirect link to heading(step-3-select-policy-evaluation-criteria)

Select the criteria Harness uses to evaluate the policy:
1. Click **Add Policy** in **Policy evaluation criteria**.
Select the policy from the list.
2. Choose the severity and action for policy violations.
You can select one of the following
  - **Warn & continue** - You will receive a warning if the policy is not met when the Service Account is evaluated, but the Service Account will be saved and you may proceed.
  - **Error and exit** - You will get an error and be exited without saving the Service Account if the policy is not met when the Service Account is examined.
Click **Apply**, and then click **Finish**.

#### Step 4: Policy enforcementDirect link to heading(step-4-policy-enforcement)

The policy set is enforced by default:
1. Now, your Policy Set is automatically set to Enforced, to make it unenforced, toggle off the **Enforced** button.

#### Step 5: Apply a policy to a service accountDirect link to heading(step-5-apply-a-policy-to-a-service-account)

Apply the policy set to a service account:
- After creating your Policy Set and adding policies, apply it to a service account.
You can add a from any module in your Project in Project setup, or in your Organization, or Account Resources.
1. "Go to **Account Settings** → **Access Control** → **Service Account**
click **New Service Account**.
Try using a name denied by your policy, e.g., **"successfuldeploy"**."
Based on your selection in the Policy Evaluation criteria, you will either receive a warning or an error.

#### Explore more on Harness policy as codeDirect link to heading(explore-more-on-harness-policy-as-code)

Go to the following resource for more on Harness policy as code:
- [Harness Policy As Code Overview](../../../../../feature-flags-classic/troubleshooting-and-resources/troubleshoot-ff-classic/harness-policy-engine.md)