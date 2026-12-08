---
title: "import-a-template-from-git"
path: /harness-ai/use-harness-platform/git-experience/import-a-template-from-git.md
depth: 3
in_degree: 3
out_degree: 5
images_b64: 0
---
#### Before you beginDirect link to heading(before-you-begin)
- Go to [Harness Git Experience Overview](../../../harness-ai/use-harness-platform/git-experience/git-experience-overview.md)
- Go to [Harness Git Experience Quickstart​](../../../harness-ai/use-harness-platform/git-experience/configure-git-experience-for-harness-entities.md)
- Go to [Templates Overview](../../../harness-ai/use-harness-platform/templates/template.md)

#### PermissionsDirect link to heading(permissions)
- To import a Template, make sure you have the **Create/Edit** permissions for Templates.

#### Import a templateDirect link to heading(import-a-template)

You can import a Template in the Account, Org, or Project scope.

This topic explains how to import a Template in the Project scope.

You can import a Template from the CI or CD module in Harness.
This topic shows you how to import a Template to the CD module.
1. In your Harness Account, go to your project.
2. In **Project Settings**, click **Templates**.
3. Click **New Template** and then click **Import From Git**.

The **Import Template From Git** settings appear.

4. Enter a **Name** for your template.
5. In **Version Label**, enter a version for the template.
6. If you are not using Harness Code Repository you will require a git connector. In **Git Connector**, select or create a Git Connector to connect to your Git repo. For steps, go to [Code Repo Connectors](https://harness.helpdocs.io/category/xyexvcc206-ref-source-repo-provider).

IMPORTANT: Connector must use the Enable API access option and Token

The Connector must use the **Enable API access** option and **Username and Token** authentication. Harness requires a token for API access. Generate the token in your account on the Git provider and add it to Harness as a Secret. Next, use the token in the credentials for the Git Connector.



For GitHub, the token must have the following scopes:


1. In **Repository**, select the repository from where you want to import the template. If you don't see your repository in the list, enter its name since only a select few repositories are filled here.

**NOTE**

Create the repository in Git before entering it in **Select Repository**. Harness does not create the repository for you.
1. In **Git Branch**, select the branch from where you want to import the template. If you don't see your branch in the list, enter its name since only a select few branches are filled here.

Create the branch in your repository before entering it in **Git Branch**. Harness does not create the branch for you.
1. Enter the **YAML Path** from where you want to import the template. All your configurations are stored in Git in the .

2. Click **Import**.
Click on your Template to proceed.
By default, Harness fetches your Template details from the default branch. If you have imported Template from some other branch, select the branch from where you imported the Template and continue.


| [Previous Manage Git-backed input sets](../../../harness-ai/use-harness-platform/git-experience/manage-input-sets-in-simplified-git-experience.md) | [Next Validate pipeline changes with dry run](../../../harness-ai/use-harness-platform/git-experience/validate-pipeline-changes-with-dry-run.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness enables you to add Templates to create reusable logic and Harness entities \(like Steps, Stages, and Pipelines\) in your Pipelines. You can link these Templates in your Pipelines or share them with your teams for improved efficiency.

Templates enhance developer productivity, reduce onboarding time, and enforce standardization across the teams that use Harness.

You can create Templates in Harness in the following ways:
- Create an inline Template and save its configuration in Harness.
- Create a remote Template and save its configuration in Git.
- Import a Template from Git and save its configuration in Git.

This topic explains how to import a Template from your Git repo to Harness.