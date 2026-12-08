---
title: "manage-rego-policy-using-git-experience"
path: /harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/manage-rego-policy-using-git-experience.md
depth: 5
in_degree: 4
out_degree: 7
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- How to .
- How to .
- How to and a Git-backed policy.

## Before you beginDirect link to heading(before-you-begin)

You need the following:
- **Harness Git Experience**: Go to [Harness Git Experience overview](../../../../../harness-platform/new-experience/harness-platform-resources/git-experience/git-experience-overview.md) to understand how Git-backed resources work.
- **Git connector**: A Harness Git connector with a Personal Access Token \(PAT\) for your Git account. Not required if you use Harness Code. Go to [Harness Git Experience quickstart](../../../../../harness-platform/new-experience/harness-platform-resources/git-experience/configure-git-experience-for-harness-entities.md) to set up a connector.
- **Policy permissions**: Create/Edit permissions for policies. Go to [RBAC in Harness](../../../../../harness-platform/new-experience/harness-platform-resources/platform-access-control.md) to configure roles.
- **Git repository**: A Git repo with at least one branch.

## Create a Git-backed Rego policyDirect link to heading(create-a-git-backed-rego-policy)

When you create a remote Rego policy in Harness, you can store it in Harness Code or in a Git provider such as GitHub. The fields that you complete depend on the provider that you select, and include the repository, the Git branch, and the Rego path where the policy file is saved.

To create a remote policy:
1. In your project, go to **Policies**.
2. Click **Create policy**. The **Create policy** panel opens.
3. Enter a **Name** for the policy.
4. In **Storage**, select your Git provider: **Harness Code**, **GitHub**, **GitLab**, **Bitbucket**, **Azure Repos**, or **Git**. **Inline** stores the policy in Harness instead of Git.
5. The fields that appear depend on the provider that you select. Select the connector, repository, and branch, and enter the Rego path where Harness stores the policy file. If a repository or branch is not listed, enter its name.
6. Click **Create**.
7. Write your Rego policy in the editor, then select **Save**.

**NON-DEFAULT BRANCH**

If you save a policy to a non-default branch and add it to an enabled policy set, evaluation fails. Harness only evaluates remote policies from the default branch.

## Import an existing policy from GitDirect link to heading(import-an-existing-policy-from-git)

If you already have a Rego policy stored in a Git repository, you can import it into Harness instead of recreating it.

To import a policy from Git:
1. In your project, go to **Policies**.
2. Click the dropdown arrow next to **Create policy**, then select **Import from Git**.
3. Enter a **Name** for the policy in Harness.
4. In **Storage**, select your Git provider.
5. Complete the fields that appear. The fields depend on the provider that you select. For a provider other than Harness Code, select the connector first. Then select the repository and branch, and enter the Rego path to the policy file.
6. Click **Import**.

Harness pulls the policy from your repository and creates it as a remote policy.

## Move an inline policy to GitDirect link to heading(move-an-inline-policy-to-git)

If you have an existing inline Rego policy stored in Harness, you can convert it to a Git-backed policy. This lets you version control the policy and use Git workflows.

To move an inline policy to Git:
1. In your project, go to **Policies**.
2. Locate the inline policy you want to move to Git.
3. Select the **More** icon at the end of the row for the policy, then select **Move to Git**. The move panel opens.
4. In **Storage**, select your Git provider: **Harness Code**, **GitHub**, **GitLab**, **Bitbucket**, **Azure Repos**, or **Git**.
5. Complete the fields that appear. The fields depend on the provider that you select. For a provider other than Harness Code, select the connector first.
6. Review the **Commit message**. Harness fills in a default message, and you can change it.
7. Click **Move to Git**.

The Git connector must have API access enabled. For providers such as GitHub, the token must have `repo` and `admin:repo_hook` scopes.

Your policy is stored in Git and appears in the policy list as a remote entity with repository details next to it.

**IMPORTANT**

After moving a policy to Git, ensure it is saved to the default branch before adding it to an enabled policy set. Policies on non-default branches will cause evaluation failures.

## Edit an existing Git-backed Rego policyDirect link to heading(edit-an-existing-git-backed-rego-policy)

To edit a remote policy, select it from the policy list. Harness opens the Rego editor with the current policy content loaded from Git.

Make your changes in the editor, then select **Save**. The **Save Policy to Git** dialog appears with these options:
- **Commit to an existing branch**: Commits your changes directly. You can optionally start a pull request to merge into another branch.
- **Commit to a new branch**: Creates a new branch with your changes. You can start a pull request from the new branch.

Select **Save** to commit the changes.

## Test policies in feature branchesDirect link to heading(test-policies-in-feature-branches)

A common workflow is to create a feature branch, test a new version of the policy there, and merge it into the default branch once validated. Harness supports this workflow directly in the policy editor.

To test a policy in a feature branch:
1. Open the policy in the Rego editor.
2. Use the branch selector at the top of the editor to switch to the feature branch where you want to make and test changes.
3. Edit the policy in your feature branch.
4. Use the **Testing Terminal** on the right side of the editor to test the policy against previous evaluations. Enter or paste a sample input payload and verify the policy behaves as expected.
5. Once the policy passes your tests, select **Save**. In the save dialog, select **Start a pull request to merge** and choose your default branch as the target.

This lets you validate policy changes in isolation before they affect live evaluations. Only the version merged into the default branch is used during actual policy evaluations.

## Next stepsDirect link to heading(next-steps)

You can manage your Rego policies as code in Git with full version control. Use feature branches to iterate on policy changes safely, and merge to the default branch when you are ready for the policy to take effect.
- Go to [Harness Policy As Code overview](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-overview.md) to learn how OPA policies are evaluated in Harness.
- Go to [Policy As Code quickstart](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/harness-governance-quickstart.md) to create your first policy and policy set.
- Go to [Harness Git Experience overview](../../../../../harness-platform/new-experience/harness-platform-resources/git-experience/git-experience-overview.md) to explore Git Experience for other Harness entities.

| [Previous Configure Git Experience for OPA](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/configure-gitexperience-for-opa.md) | [Next Build policies using Harness AI](../../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/ai-for-policies.md) |

Last updated 15 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Git Experience enables you to store and manage the Rego policies you use for governance in Harness through Git. You can keep your Harness Rego policies in a Git repository and use them for policy evaluations, giving your team full version control over governance rules.

As Rego policies become a central part of governance efforts, storing them in Git lets you use branching, pull requests, and audit history. In Harness, you can import an existing Rego policy from Git, create a remote policy that resides in a Git repository, or move an existing inline policy to Git.

**DEFAULT BRANCH ONLY**

At the time of evaluation, Harness only uses the policy stored in the default branch of the repository. Ensure all policies used in enabled policy sets are merged to the default branch. Use feature branches for testing, then merge to the default branch before enabling the policy for production evaluations.