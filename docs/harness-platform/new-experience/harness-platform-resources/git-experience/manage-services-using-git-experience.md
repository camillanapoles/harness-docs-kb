---
title: "manage-services-using-git-experience"
path: /harness-platform/new-experience/harness-platform-resources/git-experience/manage-services-using-git-experience.md
depth: 4
in_degree: 4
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

## Create a remote serviceDirect link to heading(create-a-remote-service)

You can create a service at the account, organization, or project scope. The following steps create a service at the project scope. The steps are the same for the other scopes.
1. In your project, go to **Deployments** -> **Services**. The **Store** column shows whether each service is **Inline** or stored in Git. Go to [Service](../../../../continuous-delivery/new-experience/deployment-entities/service.md) to learn more about services.
2. Click **Create service**. The **Create service** panel opens.
3. In **Deployment Target**, select the deployment type, such as **Kubernetes**.
4. Enter a **Name** for the service.
5. In **Storage**, select your Git provider: **Harness Code**, **GitHub**, **GitLab**, **Bitbucket**, **Azure Repos**, or **Git**. **Inline** stores the service in Harness instead of Git.
6. The fields that appear depend on the provider that you select. Select the connector, repository, and branch, and enter the YAML path for the service file. If a repository or branch is not listed, enter its name.
7. Click **Create**.

Create the repository and the branch in your Git provider before you select them. Harness does not create them for you. Save the service to the default branch on the first save. You can then create other branches to hold different versions of the service.

**Storage is set when you create the service**

**Move to Git** is available for pipelines and policies only. To store a service in Git, select a Git provider in **Storage** when you create the service.

The new service shows its repository details. Select the YAML path to view the service YAML file in your Git repository.

## Add remote services to a pipelineDirect link to heading(add-remote-services-to-a-pipeline)

You can add a remote service to a pipeline whether the pipeline is inline or remote. The deployment type of the service must match the deployment type of the stage where you add it.

To add a remote service to a pipeline stage:
1. In the stage wizard, go to **Configure services**.
2. Select the remote service.

**Branch resolution**

When you link a remote service to a pipeline, the branch of the service is displayed as `__DEFAULT__`.
- If the pipeline and the service are in the same repository, `__DEFAULT__` resolves to the branch of the pipeline.
- If the pipeline and the service are in different repositories, `__DEFAULT__` resolves to the main branch of the repository where the service resides.
- If a remote pipeline uses a remote stage template that contains a remote service, the service and the pipeline must be in the same repository. In that case, the pipeline branch defaults to the main branch. This configuration does not work when the service is in a different repository.

## Next stepsDirect link to heading(next-steps)
- [Manage environments using Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/manage-environments-using-git-experience.md): Store environments in Git.
- [Git Experience settings](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/git-settings.md): Set the default store type, repository, and connector.

| [Previous Set up bidirectional sync for Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/gitexp-bidir-sync-setup.md) | [Next Manage environments using Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/manage-environments-using-git-experience.md) |

Last updated 14 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can store a Harness service inline, in Harness, or remotely, as a YAML file in your Git repository. This topic explains how to create a remote service and use it in a pipeline.