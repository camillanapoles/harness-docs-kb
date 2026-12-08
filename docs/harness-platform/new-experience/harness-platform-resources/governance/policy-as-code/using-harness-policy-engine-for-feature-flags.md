---
title: "Deny flags that aren't booleans"
path: /harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/using-harness-policy-engine-for-feature-flags.md
depth: 5
in_degree: 4
out_degree: 4
images_b64: 0
---
# Deny flags that aren't booleans
deny[sprintf("feature flag '%s' isn't of type boolean", [input.flag.identifier])] {
input.flag.kind != "boolean"
}
```
---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic describes how to create policies using the Harness Policy As Code and apply them to your Feature Flags. Harness Policy As Code uses the Open Policy Agency \(OPA\) to store policies on the Harness platform. Go to [Harness Policy As Code Overview](../../../../../feature-flags-classic/troubleshooting-and-resources/troubleshoot-ff-classic/harness-policy-engine.md) to understand how OPA and Harness Policy As Code work together.

### Before you beginDirect link to heading(before-you-begin)
- Ensure you have read and understood [Harness Policy As Code Overview](../../../../../feature-flags-classic/troubleshooting-and-resources/troubleshoot-ff-classic/harness-policy-engine.md).
- Ensure you have [created your project and environment](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-creating-flag/create-a-feature-flag.md) in the Harness platform.
- Policies use OPA authoring language Rego. New to Rego? Use the following resources to learn it:
 - Free online course on Rego from Styra founder and OPA co-creator Tim Hendricks: [OPA Policy Authoring](https://academy.styra.com/courses/opa-rego).
 - Go to [Policy Language](https://www.openpolicyagent.org/docs/latest/policy-language/) from OPA to review Rego syntax. The [Rego Cheat Sheet](https://dboles-opa-docs.netlify.app/docs/v0.10.7/rego-cheatsheet/) is also helpful to have on hand.

#### Step: Create and apply a policyDirect link to heading(step-create-and-apply-a-policy)

To create and apply a policy, follow the steps below:

**Step 1: Create a Policy**

The first step of using policies with your Feature Flags is creating a policy.
1. In Harness Platform, select **Feature Flags**, and then select your project.
2. In **Project Setup**, click **Policies**.

You can view an overview of your policies and how many times they have been evaluated on the [Overview](../../../../../feature-flags-classic/troubleshooting-and-resources/troubleshoot-ff-classic/harness-policy-engine.md) page.
1. Select **Policies**, and then select **New Policy**.
2. In the **New Policy** page, enter the **Name** of the Policy, and then select **Apply**. This is the Policy name that appears on the Policy Overview page.
3. Then, you can either enter your own Rego policy or use a pre-existing policy from the policy library.

Policies are written in Rego. Go to the [OPA documentation for Policy Language](https://www.openpolicyagent.org/docs/latest/policy-language/) to learn more about Rego.

**Use Your Own Rego Policy**

To use your own Rego policy:
1. Enter your Rego policy into the policy editor. For example:
2. Click **Save**.

**Use an Existing Rego Policy from the Harness Policy Library**

To select a pre-existing policy:
1. In the right-hand panel, click the **Library**.
2. In the **Entity** drop-down menu, select **Flags**.
3. Select a pre-existing flag policy from the list. The Rego code will populate in the **Library** editor.
4. Click **Use this Sample**.
5. In **File Overwrite**, click **Confirm** to add the sample to your editor.
6. Click **Save**.

**Use the Testing Terminal to Check Your Code**
1. To check your policy code is valid, test your policy against a previous **Policy Evaluation** in the **Testing Terminal**:

You can only test a policy in the Testing Terminal if you have previously run a Policy Evaluation. If you are creating your first ever policy for the Project, continue to . After you have applied your first policy to a Feature Flag, you can then use the Testing Terminal.
1. In the **Testing Terminal**, click **Select Input.**
2. Select **Feature Flag** as the **Entity Type**. **Event Type** and **Action** are automatically completed.
3. Select the **Feature Flag** you want to test, then click **Apply**. This will automatically populate the **Testing Terminal** using the details of the Feature Flag you selected.
4. Click **Test**. Depending on whether the updated policy successfully applies to the existing Feature Flag, you receive one of the following:
- **Input failed Policy Evaluation**: The Feature Flag doesn’t adhere to the updated policy.
- **Input succeeded Policy Evaluation**: The Feature Flag adheres to the updated policy.

**Step 2: Add the Policy to a Policy Set**

After you create an individual policy, you must add it to a Policy Set before you can apply it to your Feature Flags.
1. In **Policies**, click **Policy Sets**, then click **New Policy Set**.
2. In **Name**, enter the name of the Policy Set.
3. \(Optional\) In **Description**, enter a description of the Policy Set.
4. In **Entity type** that this policy applies to, select **Feature Flag**.
5. In **On what event should the Policy Set be evaluated**, select **On save**, then click **Continue**.

Policies are not automatically applied to existing Feature Flags. Policies can be applied to Feature Flags only on a save when they are created, updated, or switched on or off.
1. In Policy evaluation criteria, click **Add Policy**, then click your Project to display all the policies you created for that project.
2. Select the policy you want to use. In the drop down menu next to the policy name, select the severity and action you want to apply when the policy isn’t adhered to:
- **Warn & continue**: If a policy isn’t met when the Feature Flag is evaluated, you receive a warning but the flag is saved and you can continue.
- **Error and exit:** If a policy isn’t met when the Feature Flag is evaluated, you receive an error and are exited without saving the flag.
1. Click **Apply**, then click **Finish**.
2. The Policy Set is automatically set to Enforced, to make it unenforced, toggle off the **Enforced** button.

You need to enforce the policy before it evaluates your Feature Flags.

#### Step: Apply a policy to a feature flagDirect link to heading(step-apply-a-policy-to-a-feature-flag)

After you have created your Policy Set and added your policies to it, apply the policy to a Feature Flag.
1. In Harness Platform, click **Feature Flags**.
2. Click **\+ Flag**.
3. [Create a new Feature Flag](../../../../../feature-flags-classic/use-feature-flags-classic/use-ff-classic/ff-creating-flag/create-a-feature-flag.md). Make sure the flag [adheres to the policy you are testing](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/using-harness-policy-engine-for-feature-flags.md).
4. Click **Save and Close**. The result is one of the following:
- **Success**: When you save the flag, the policy rule is evaluated, returns Flag created, and the flag is saved.
- **Failure**:
 - If you selected **Warn and continue** when creating the policy, the flag is saved but you receive the following warning message:
 - If you selected **Error and exit** when creating the policy, the flag doesn’t save and you receive the following error message:

After you have successfully created a Policy Set and applied it to your feature flags, you can:
#### Edit a policyDirect link to heading(edit-a-policy)

After you have created a policy, you can edit it by renaming it or updating its rules in the policy editor.
1. In Feature Flags, click **Policies**.
2. Click **Policies**, then click the three dots next to the policy you want to change, then click **Edit**.
3. To update the policy name, click **Edit Policy**.
4. Enter the new name and click **Apply**.
5. To update the policy rules, edit the Rego code in the policy editor.
6. Test the updated policy in the Testing Terminal against a previous Policy Evaluation to ensure it is valid. Go to [Step 9 in Create a Policy](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/using-harness-policy-engine-for-feature-flags.md) for details on how to do this.
7. When you've made all the changes, click **Save**.

#### Edit a policy setDirect link to heading(edit-a-policy-set)

You can edit a Policy Set to amend the name or add a new policy.
1. In Feature Flags, click **Policies**.
2. Click **Policy Sets**, then click the three dots next to the Policy Set you want to change, then click **Edit**.
3. The Policy Set's settings are displayed. Follow the steps in [Add the Policy to a Policy Set](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/using-harness-policy-engine-for-feature-flags.md) to edit the details.
4. Click **Apply**, then click **Finish**.

#### View a history of policy evaluationsDirect link to heading(view-a-history-of-policy-evaluations)

You can view all failures, warnings, and successes of evaluations for each of your Policy Sets.
1. In Feature Flags, click **Policies**. On the Overview page, you can view the total number of:
- Policy Sets.
- Policy Sets in effect.
- Number of policies across all Policy Sets.
- Policy evaluations.
- Passed, failed, and warning results from evaluations.
1. Click **Evaluation**.
2. To view further details of a particular evaluation, click on it and expand the relevant evaluation.

#### See alsoDirect link to heading(see-also)

For more background on how Harness Policy As Code works, go to the following resource:
- [Harness Policy As Code Overview](../../../../../feature-flags-classic/troubleshooting-and-resources/troubleshoot-ff-classic/harness-policy-engine.md)

| [Previous Enforce policies on steps](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/using-policy-enforcement-on-pipeline-steps.md) | [Next Policy as Code for connectors](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/add-a-governance-policy-step-to-a-connector.md) |

Last updated 1 month ago

Was this helpful?
```
package feature_flags