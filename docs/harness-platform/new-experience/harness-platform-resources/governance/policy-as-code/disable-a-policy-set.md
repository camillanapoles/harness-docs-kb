---
title: "disable-a-policy-set"
path: /harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/disable-a-policy-set.md
depth: 5
in_degree: 3
out_degree: 4
images_b64: 0
---
#### Before you beginDirect link to heading(before-you-begin)
- [Harness Policy As Code Overview](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-overview.md)
- [Harness Policy As Code Quickstart](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-quickstart.md)

#### Step 1: Locate the Policy SetDirect link to heading(step-1-locate-the-policy-set)

In your Harness account/Org/Project, click **Policies**.

Click **Policy Sets**.

Toggle the **Enforced** setting to off.

#### NotesDirect link to heading(notes)
- To prevent issues with team members Pipelines and resources when creating a new Policy Set, a new Policy Set is disabled by default.

#### See alsoDirect link to heading(see-also)
- [Add a Policy Step to a Pipeline](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/add-a-governance-policy-step-to-a-pipeline.md)

| [Previous Policy As Code quickstart](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-quickstart.md) | [Next Using Harness Policy as Code for Variables](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/using-harness-policy-as-code-for-variables.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

By default, a new Harness Policy Set is disabled. This default prevents someone from enforcing a Policy Set and accidentally impacting Pipelines and other Harness resources.

In some cases, you might have an enabled Policy Set and need to disable it. For example, if a Policy Set is enabled and an unintended Pipeline or other resource does not pass the Policy Set's evaluation, you will receive a failure, like this:

You can contact your Harness account admin to resolve the issue or, if the Policy Set is in error, you can disable it by locating the Policy Set and toggling the **Enforced** setting to off: