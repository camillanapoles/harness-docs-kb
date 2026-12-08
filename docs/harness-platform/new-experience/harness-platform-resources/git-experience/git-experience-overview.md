---
title: "git-experience-overview"
path: /harness-platform/new-experience/harness-platform-resources/git-experience/git-experience-overview.md
depth: 4
in_degree: 7
out_degree: 10
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- What Git Experience is and how differ.
- Which and Git Experience supports.
- How to Git Experience.

## Inline and remote storageDirect link to heading(inline-and-remote-storage)

Harness stores an entity in one of two ways:
- **Inline**: Harness stores the entity in Harness. This is the default.
- **Remote**: Harness stores the entity as a YAML file in your Git repository. You save changes by committing to a branch, and you can review, roll back, and audit changes with your usual Git workflow.

You select the storage type in **Storage** while you create an entity. Go to [Git Experience settings](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/git-settings.md) to set the default store type or to enforce remote storage.

## Supported Git providersDirect link to heading(supported-git-providers)

The **Storage** list in the create panel shows the Git providers that you can use for a remote entity:
- Harness Code
- GitHub
- GitLab
- Bitbucket
- Azure Repos
- Git

## Supported entitiesDirect link to heading(supported-entities)

You can store the following entities remotely in Git:
- **Pipelines**: Go to [Harness Git Experience Quickstart](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/configure-git-experience-for-harness-entities.md) to create a remote pipeline.
- **Services**: Go to [Manage services using Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/manage-services-using-git-experience.md) to create a remote service.
- **Environments**: Go to [Manage environments using Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/manage-environments-using-git-experience.md) to create them remotely.
- **Policies**: Go to [Manage a Rego policy using Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/governance/policy-as-code/manage-rego-policy-using-git-experience.md) to create, import, or move OPA Rego policies in Git.

## Configure and monitor Git ExperienceDirect link to heading(configure-and-monitor-git-experience)

Use the following topics to configure Git Experience and to monitor how it syncs:
- **Settings**: Set the default store type, default repository, allowed repositories, and default connector, or enforce remote storage. Go to [Git Experience settings](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/git-settings.md).
- **Bidirectional sync**: Register a webhook so that changes you commit directly in Git appear in Harness. Go to [Set up bidirectional sync for Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/gitexp-bidir-sync-setup.md).
- **Health monitoring**: Check webhook coverage, Git provider rate-limit consumption, and webhook events. Go to [Git Experience Health Status Page](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/git-sync-health-page.md).
- **Rate limits**: Reduce the chance of reaching a Git provider rate limit. Go to [Harness Git Rate Limits Best Practices](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/git-ratelimit-bestpractice.md).

## Next stepsDirect link to heading(next-steps)
- [Harness Git Experience Quickstart](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/configure-git-experience-for-harness-entities.md): Create and run a remote pipeline.
- [Move inline entities to Git](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/move-inline-entities-to-git.md): Convert an existing inline pipeline or policy to a remote one.
- [Manage services using Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/manage-services-using-git-experience.md): Store services in Git.
- [Manage environments using Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/manage-environments-using-git-experience.md): Store environments in Git.

| [Previous Git Experience](../../../../harness-platform/new-experience/harness-platform-resources/git-experience.md) | [Next Harness Git Experience Quickstart](../../../../harness-platform/new-experience/harness-platform-resources/git-experience/configure-git-experience-for-harness-entities.md) |

Last updated 14 hours ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Git Experience lets you store your pipelines and other entities as YAML files in a Git repository, so Git becomes the source of truth for your configuration. When you create an entity, you choose where Harness stores it: inline in Harness, or remotely in Git.