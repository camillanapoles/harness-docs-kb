---
title: "gitops-vs-gitex-vs-config"
path: /continuous-delivery/use-gitops/get-started/gitops-vs-gitex-vs-config.md
depth: 3
in_degree: 1
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- Understand how .

## Differences between the Git-based featuresDirect link to heading(differences-between-the-git-based-features)

The following list describes each Git-based feature:
- **Harness GitOps:** Manages infrastructure and service deployments by syncing the desired state from Git to the live cluster state. Changes in the source manifest repo automatically trigger synchronization, enabling both cluster bootstrapping and full-service deployments. Go to [Harness GitOps Basics](../../../continuous-delivery/use-gitops/get-started/harness-git-ops-basics.md) to learn more about Harness GitOps.
- **Config-as-Code:** Harness supports full YAML-based configuration of pipelines and other Harness entities. Harness Pipeline Studio provides an integrated YAML editor with hints and autocomplete for defining and managing configurations. Go to [Create a pipeline](../../../harness-platform/use-harness-platform/pipelines/create-pipeline-quickstart.md) to learn more about YAML-based pipeline configuration.
- **Harness Git Experience:** Synchronizes pipelines and other entities with Git repositories, allowing changes to be managed directly in Git or through the Harness Manager UI. Go to [Harness Git Experience overview](../../../harness-platform/use-harness-platform/git-experience/git-experience-overview.md) to learn more about Harness Git Experience.

| [Previous Migrate from Flux](../../../continuous-delivery/use-gitops/get-started/migrate-flux-to-argo.md) | [Next Entities](../../../continuous-delivery/use-gitops/gitops-entities.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness has multiple Git-based features, so understand the differences.