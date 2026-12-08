---
title: "move-inline-entities-to-git"
path: /harness-platform/new-experience/harness-platform-resources/git-experience/move-inline-entities-to-git.md
depth: 4
in_degree: 3
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- Why you might .
- How to to Git.
- How to to Git.

## Benefits of storing entities in GitDirect link to heading(benefits-of-storing-entities-in-git)

Storing a pipeline in a Git repository provides the following benefits:
- **Version control**: You can track changes and roll back if necessary.
- **Collaboration**: Multiple people can work on a pipeline at the same time, and you can review and merge changes.
- **Reusability**: You can use the pipeline in different projects or environments.
- **Compliance**: Git history helps with compliance and auditing.
- **Security**: Only authorized people can access the repository.

**Move to Git is available for pipelines and policies**

Services and environments do not have a **Move to Git** option. Select a Git provider in **Storage** when you create them. Go to [Manage services using Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/manage-services-using-git-experience.md) and [Manage environments using Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/manage-environments-using-git-experience.md) to learn more.

## Move an inline pipelineDirect link to heading(move-an-inline-pipeline)

The **Store** column on the **Pipelines** page shows **Inline** for a pipeline that Harness stores in Harness. To move an inline pipeline to Git:
1. In your project, go to **Deployments** -> **Pipelines**.
2. Select the **More** icon at the end of the row for the inline pipeline, then select **Move to Git**. The **Move Pipeline to git** panel opens.
3. In **Storage**, select your Git provider: **Harness Code**, **GitHub**, **GitLab**, **Bitbucket**, **Azure Repos**, or **Git**.
4. Complete the fields that appear. The fields depend on the provider that you select. For Harness Code, select the repository. For any other provider, select the connector first. Go to [Code Repo Connectors](../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-git-connector.md) to create one. The connector must have API access enabled.
5. Review the **Commit message**. Harness fills in a default message, and you can change it.
6. Click **Move to Git**.

The pipeline appears in the list as a remote pipeline, and its **Store** column shows the Git provider.

Create the repository in your Git provider before you select it. Harness does not create it for you.

## Move an inline policyDirect link to heading(move-an-inline-policy)

You can also move an inline Rego policy to Git. Go to for the steps.

## Next stepsDirect link to heading(next-steps)
- [Git Experience settings](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/git-settings.md): Set the default store type, repository, and connector.
- [Set up bidirectional sync for Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/gitexp-bidir-sync-setup.md): Keep Harness in sync with changes that you commit directly in Git.

| [Previous Manage environments using Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/manage-environments-using-git-experience.md) | [Next Git Experience settings](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/git-settings.md) |

Last updated 14 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can move an inline pipeline or an inline policy to Git. Harness then stores the entity as a YAML or Rego file in your repository, and the entity becomes a remote entity.