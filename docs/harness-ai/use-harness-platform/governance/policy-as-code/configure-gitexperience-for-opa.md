---
title: "configure-gitexperience-for-opa"
path: /harness-ai/use-harness-platform/governance/policy-as-code/configure-gitexperience-for-opa.md
depth: 4
in_degree: 8
out_degree: 5
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

To create a remote policy, you must have:
- **Create/Edit** permissions for policies.
- A Git repo with at least one branch.
- A Git connector with a Personal Access Token \(PAT\) for your Git account.​​
- A PAT for your Git account.
 - Harness needs the PAT to use the Git platform APIs.
 - You add the PAT to Harness as an [encrypted text](../../../../harness-ai/use-harness-platform/secrets/add-use-text-secrets.md), and it is encrypted using a Harness Secret Manager.
 - Your Git Personal Access Token is stored in your Harness secret and is a private key to which only you have access. This secret cannot be accessed or referenced by any other user.

### Important notesDirect link to heading(important-notes)

Keep the following in mind when working with remote policies:
- This feature is currently not supported in Harness Self-Managed Enterprise Edition.

### Demo videoDirect link to heading(demo-video)

### Create a remote policyDirect link to heading(create-a-remote-policy)

To create a remote policy in Harness:
1. Select **Policies** and then select **New Policy**.
2. Enter a name for your policy.
3. Select **Remote**. The additional settings appear to configure Git Experience.
4. In **Git Connector**, select or create a Git Connector to the repo for your Project. Go to [Code Repo Connectors](../../../../harness-ai/use-harness-platform/connectors/code-repositories/code-repositories-connectors-overview.md) to create a connector.
5. In **Repository**, select your repository. If your repository isn't listed, enter its name since only a select few repositories are filled here.
6. In **Git Branch**, select your branch. If your branch isn't listed, enter its name since only a select few branches are filled here.
7. Harness pre-populates the **Rego Path**. You can change this path and the file name. Policies use OPA authoring language Rego. Go to [OPA Policy Authoring](https://academy.styra.com/courses/opa-rego) to learn the Rego syntax.
8. Click **Apply**.
9. Enter your own Rego policy and select **Save**.
The **Save Policy to Git** settings appear.
10. In **Select Branch to Commit**, commit to an existing branch. You can start a pull request if you like. The **Commit to a new branch** option is disabled, because Git Experience for policies does not support creating a new branch.
11. Select **Save**.

Your policy now appears in the list as a remote policy with the repository details next to it.

Harness displays the last sync details for this remote policy as well as the **Commit ID**. The sync frequency is every five minutes. Each time the **Commit ID** changes, the latest policy is pulled from Git.

**IMPORTANT**

Harness always evaluates policies using the main or default branch of the Git repository. Policies are not evaluated until you commit them to the default branch of your repository. To do this, you can merge them or commit directly to the default branch.

| [Previous Run policies in your own environment](../../../../harness-ai/use-harness-platform/governance/policy-as-code/run-policies-in-your-environment.md) | [Next Manage Rego Policies in Git](../../../../harness-ai/use-harness-platform/governance/policy-as-code/manage-rego-policy-using-git-experience.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can create policies and store them in your Git repository. These policies are called remote policies. Whenever you modify your policy and push the changes, Harness uses the updated policies.

For information on creating an inline policy, go to [Harness Policy As Code Quickstart](../../../../harness-ai/use-harness-platform/governance/policy-as-code/harness-governance-quickstart.md).

This topic explains how to create a remote policy and apply it using Harness Git Experience.

You can store your policies in one of the following Git providers:
- GitHub
- Bitbucket Cloud
- Bitbucket Server
- Azure Repos