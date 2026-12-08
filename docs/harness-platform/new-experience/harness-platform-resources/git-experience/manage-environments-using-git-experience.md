---
title: "manage-environments-using-git-experience"
path: /harness-platform/new-experience/harness-platform-resources/git-experience/manage-environments-using-git-experience.md
depth: 4
in_degree: 3
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- How to .

## Before you beginDirect link to heading(before-you-begin)

You need the following:
- A Git repository with at least one branch.
- A Git connector for your repository. Go to [Code Repo Connectors](../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-git-connector.md) to create one. The connector must have API access enabled. You do not need a connector if you use Harness Code.

## Create a remote environmentDirect link to heading(create-a-remote-environment)

You can create an environment at the account, organization, or project scope. The following steps create an environment at the project scope. The steps are the same for the other scopes.
1. In your project, go to **Deployments** -> **Environments**. The **Store** column shows whether each environment is **Inline** or stored in Git. Go to [Environment](../../../../continuous-delivery/new-experience/deployment-entities/environment.md) to learn more about environments.
2. Click **Create environment**. The **Create environment** panel opens.
3. Enter a **Name** for the environment.
4. In **Storage**, select your Git provider: **Harness Code**, **GitHub**, **GitLab**, **Bitbucket**, **Azure Repos**, or **Git**. **Inline** stores the environment in Harness instead of Git.
5. The fields that appear depend on the provider that you select. Select the connector, repository, and branch, and enter the YAML path for the environment file. If a repository or branch is not listed, enter its name.
6. Click **Create**.

Create the repository and the branch in your Git provider before you select them. Harness does not create them for you. Save the environment to the default branch on the first save. You can then create other branches to hold different versions of the environment.

**Storage is set when you create the entity**

**Move to Git** is available for pipelines and policies only. To store an environment in Git, select a Git provider in **Storage** when you create it.

The new environment shows its repository details. Select the YAML path to view the environment YAML file in your Git repository.

## Add a remote environment to a pipelineDirect link to heading(add-a-remote-environment-to-a-pipeline)

You add a remote environment to a pipeline stage in the same way as an inline environment.

To add a remote environment to a pipeline stage:
1. In the stage wizard, go to **Configure environments**.
2. Select **Environment** to deploy to one or more environments.
3. In **Environment**, select the remote environment.
4. In **Infrastructure selection method**, select **Deploy to all**, **Deploy to filtered list**, or **Select infrastructures manually**.

**Branch resolution**

When you link a remote environment to a pipeline, the branch of the environment is displayed as `__DEFAULT__`.
- If the pipeline and the environment are in the same repository, `__DEFAULT__` resolves to the branch of the pipeline.
- If the pipeline and the environment are in different repositories, `__DEFAULT__` resolves to the main branch of the repository where the environment resides.
- If a remote pipeline uses a remote stage template that contains a remote environment, the environment and the pipeline must be in the same repository. In that case, the branch is the branch where the template resides. This configuration does not work when the environment is in a different repository.

## TroubleshootingDirect link to heading(troubleshooting)

The linked environment branch shows \_\_DEFAULT\_\_

This is expected. `__DEFAULT__` resolves to the branch of the pipeline when the pipeline and the environment are in the same repository, or to the main branch of the environment repository when they are in different repositories.

A remote stage template with a remote environment does not resolve correctly

If the remote environment and the remote pipeline that uses the stage template are in different repositories, the branch resolution described above does not apply, and the configuration does not work. Store the environment and the pipeline in the same repository.

## Next stepsDirect link to heading(next-steps)
- [Manage services using Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/manage-services-using-git-experience.md): Store services in Git.
- [Git Experience settings](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/git-settings.md): Set the default store type, repository, and connector.

| [Previous Manage services using Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/manage-services-using-git-experience.md) | [Next Move inline entities to Git](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/move-inline-entities-to-git.md) |

Last updated 14 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can store a Harness environment inline, in Harness, or remotely, as a YAML file in your Git repository. This topic explains how to create a remote environment and use it in a pipeline.