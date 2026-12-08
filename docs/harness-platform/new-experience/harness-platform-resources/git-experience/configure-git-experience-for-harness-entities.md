---
title: "configure-git-experience-for-harness-entities"
path: /harness-platform/new-experience/harness-platform-resources/git-experience/configure-git-experience-for-harness-entities.md
depth: 4
in_degree: 6
out_degree: 4
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- How to .
- How to and choose where Harness stores the copy.
- How Harness a remote pipeline.

## Before you beginDirect link to heading(before-you-begin)

You need the following:
- A Git repository with at least one branch, such as `main`. For most Git providers, adding a README file to a new repository creates the branch.
- A Git connector for your repository. Go to [Code Repo Connectors](../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-git-connector.md) to create one. The connector must have API access enabled, and the token that it uses must be able to read and write to the repository. You do not need a connector if you use Harness Code.
- Permission to create pipelines and to run them. For example, the **Pipeline Executor** role in **Project settings** -> **Access Control** -> **Roles** grants permission to run pipelines.

Go to to review the providers that you can use.

## Create a remote pipelineDirect link to heading(create-a-remote-pipeline)

To create a remote pipeline:
1. In your project, go to **Deployments** -> **Pipelines**.
2. Click **Create pipeline**. The **Create pipeline** panel opens.
3. Enter a **Name** for the pipeline.
4. In **Storage**, select your Git provider: **Harness Code**, **GitHub**, **GitLab**, **Bitbucket**, **Azure Repos**, or **Git**. **Inline** stores the pipeline in Harness instead of Git.
5. The fields that appear depend on the provider that you select. Select the connector, repository, and branch, and enter the YAML path for the pipeline file. If a repository or branch is not listed, enter its name.
6. Select **Start**.

Create the repository and the branch in your Git provider before you select them. Harness does not create them for you.

Your administrator can preselect the store type, repository, and connector, or can allow only remote pipelines. Go to [Git Experience settings](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/git-settings.md) to review these settings.

## Save changes to GitDirect link to heading(save-changes-to-git)

To save a pipeline to Git:
1. Add a stage to the pipeline and configure it.
2. Save the pipeline. Harness commits the pipeline YAML to the repository and branch that you selected.
3. Open the YAML file in your Git repository to confirm that it exists.

## Clone a pipelineDirect link to heading(clone-a-pipeline)

When you clone a pipeline, you choose where Harness stores the copy. To clone a pipeline:
1. In your project, go to **Deployments** -> **Pipelines**.
2. Select the **More** icon at the end of the row for the pipeline, then select **Clone**.
3. In **Storage**, select **Inline** or a Git provider. The options are the same as the options that you see when you create a pipeline.

## Run the pipelineDirect link to heading(run-the-pipeline)

To run a remote pipeline:
1. In your project, go to **Deployments** -> **Pipelines**, and then select your pipeline.
2. Select **Run**.

Harness loads a remote pipeline from the branch where you saved it:
- If you saved the pipeline on the default branch, Harness loads it from the default branch.
- If you saved the pipeline on a non-default branch, Harness uses the metadata of the pipeline to load it from that branch.
- If you saved the pipeline in a branch that no longer exists, Harness shows an error. Select a branch to load the pipeline.

## TroubleshootingDirect link to heading(troubleshooting)

Pipeline not found when loading from a non-default branch

If you saved your remote pipeline in a branch that is no longer available, Harness shows an error. Select a branch to load your pipeline.

## Next stepsDirect link to heading(next-steps)
- [Git Experience settings](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/git-settings.md): Set the default store type, repository, and connector.
- [Set up bidirectional sync for Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/gitexp-bidir-sync-setup.md): Keep Harness in sync with changes that you commit directly in Git.

| [Previous Harness Git Experience overview](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/git-experience-overview.md) | [Next Set up bidirectional sync for Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/gitexp-bidir-sync-setup.md) |

Last updated 14 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This quickstart shows you how to create a remote pipeline, which Harness stores as a YAML file in your Git repository, and how to run it.