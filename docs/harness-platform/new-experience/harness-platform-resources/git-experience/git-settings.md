---
title: "git-settings"
path: /harness-platform/new-experience/harness-platform-resources/git-experience/git-settings.md
depth: 4
in_degree: 7
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to .
- How to .
- How to .
- How to .

## Open the Git Experience settingsDirect link to heading(open-the-git-experience-settings)

The Git Experience settings are available at the account, organization, and project scope. Each setting shows a badge that tells you where its value comes from:
- **Default**: No one has set a value, so Harness uses the built-in default.
- **Inherited from Org**: The value comes from the parent organization. The badge names the scope that supplies the value.

To open the settings:
1. Go to the scope where you want to change the settings. For a project, select **Project settings**.
2. Select **Default Settings**.
3. Select **Git Experience**.
4. Change the settings you need, and then select **Save**. To discard your changes, select **Cancel**.

## Enforce Git ExperienceDirect link to heading(enforce-git-experience)

Use **Enforce Git Experience** to make sure users save pipelines in Git only. When you set **Enforce Git Experience** to **True**, users cannot create inline pipelines and must create remote pipelines instead. The default value is **False**.

## Default store type for entitiesDirect link to heading(default-store-type-for-entities)

Use **Default Store Type For Entities** to choose the storage that Harness preselects when you create an entity. The options are **Inline** and **Remote**.
- **Inline**: Harness stores the pipeline in Harness.
- **Remote**: Harness stores the pipeline as a YAML file in your Git repository.

Users can still choose a different storage option while creating a pipeline, unless you enforce Git Experience.

## Default repositoryDirect link to heading(default-repository)

Use **Default Repository** to enter the name of the repository that Harness preselects when you create a remote entity.

## Allowed repositoriesDirect link to heading(allowed-repositories)

Use **Allowed Repositories** to limit the repositories that users can choose for remote entities. Enter a repository name and press Enter to add it to the list.

## Default connectorDirect link to heading(default-connector)

Use **Default Connector** to select the Git connector that Harness preselects when you create a remote entity. Users can select a different connector if necessary. Go to [Code Repo Connectors](../../../../harness-platform/new-experience/harness-platform-resources/connectors/code-repositories/add-git-connector.md) to create a connector.

## Next stepsDirect link to heading(next-steps)
- [Harness Git Experience Quickstart](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/configure-git-experience-for-harness-entities.md): Create and run a remote pipeline.
- [Git Experience overview](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/git-experience-overview.md): Review the Git providers and entities that Git Experience supports.

| [Previous Move inline entities to Git](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/move-inline-entities-to-git.md) | [Next Harness Git Rate Limits Best Practices](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/git-ratelimit-bestpractice.md) |

Last updated 14 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Git Experience settings control where Harness stores new pipelines and which repositories and connector Harness preselects when you create a remote entity. You set them under **Default Settings**.