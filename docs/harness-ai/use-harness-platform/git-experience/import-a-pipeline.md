---
title: "import-a-pipeline"
path: /harness-ai/use-harness-platform/git-experience/import-a-pipeline.md
depth: 3
in_degree: 3
out_degree: 6
images_b64: 0
---
#### Before you beginDirect link to heading(before-you-begin)
- [Harness Git Experience Overview](../../../harness-ai/use-harness-platform/git-experience/git-experience-overview.md)
- [Harness Git Experience Quickstart​](../../../harness-ai/use-harness-platform/git-experience/configure-git-experience-for-harness-entities.md)
- [Manage a Harness Pipeline Repo Using Git Experience](../../../harness-ai/use-harness-platform/git-experience/manage-a-harness-pipeline-repo-using-git-experience.md)

#### PermissionsDirect link to heading(permissions)
- Make sure you have **Create/Edit** permissions for Pipelines.

#### Import pipelineDirect link to heading(import-pipeline)

You can import a Pipeline from the CI or CD module in Harness.

This topic shows you how to import a Pipeline to the CD module.
1. Select your project, then select **Pipelines**.
2. Select **Import From Git**.

The **Import Pipeline From Git** settings appear.

3. Enter a **Name** for your Pipeline.
4. If you are not using Harness Code Repository you will require a git connector. In **Git Connector**, select or create a Git Connector to connect to your Git repo. For steps, go to [Code Repo Connectors](../../../harness-ai/use-harness-platform/connectors/code-repositories/code-repositories-connectors-overview.md).

IMPORTANT: Connector must use the Enable API access option and Token

The Connector must use the Enable API access option and Username and Token authentication. Harness requires the token for API access. Generate the token in your account on the Git provider and add it to Harness as a Secret. Next, use the token in the credentials for the Git Connector.​



For GitHub, the token must have the following scopes:



Here's an example of a GitHub Connector that has the correct settings:

​


1. In **Repository**, select the repository from where you want to import the pipeline. If your repository isn't listed, enter its name since only a select few repositories are filled here.

Create the repository in Git before entering it in **Select Repository**. Harness does not create the repository for you.
1. In **Git Branch**, select the branch from where you want to import the pipeline. If your branch isn't listed, enter its name since only a select few branches are filled here.

Create the branch in your repository before entering it in **Git Branch**. Harness does not create the branch for you.
1. Enter the **YAML Path** from where you want to import the pipeline. All your configurations are stored in Git in the .

Make sure that your YAML path starts with `.harness/` and the YAML file already exists in the specified Git repo and branch.
1. Click **Import**.
Click on your Pipeline to proceed.
By default, Harness fetches your Pipeline details from the default branch. If you have imported Pipeline from some other branch you will see the below error.

Select the branch from where you imported the Pipeline and continue.

#### See alsoDirect link to heading(see-also)
- [Manage input sets and triggers in simplified Git Experience​](../../../harness-ai/use-harness-platform/git-experience/manage-input-sets-in-simplified-git-experience.md)
- [Manage a Harness Pipeline Repo Using Git Experience](../../../harness-ai/use-harness-platform/git-experience/manage-a-harness-pipeline-repo-using-git-experience.md)

| [Previous Harness Git Rate Limits Best Practices](../../../harness-ai/use-harness-platform/git-experience/git-ratelimit-bestpractice.md) | [Next Manage a Harness pipeline repo using Git Experience](../../../harness-ai/use-harness-platform/git-experience/manage-a-harness-pipeline-repo-using-git-experience.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness lets you create a Pipeline in the following ways:
- Create an inline Pipeline and save its configuration in Harness.
- Create a remote Pipeline and save its configuration in Git.
- Import a Pipeline from Git and save its configuration in Git.

This topic explains how to import a Pipeline from your Git repo to Harness.