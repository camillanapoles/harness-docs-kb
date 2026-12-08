---
title: "git-revert-commit"
path: /continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/git-revert-commit.md
depth: 4
in_degree: 2
out_degree: 6
images_b64: 0
---
## What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will learn how to use the git-revert-commit plugin in a **Plugin** step to revert a Git commit based on the commit SHA in the pipeline context.

## Before you beginDirect link to heading(before-you-begin)

Before you use the plugin, make sure you have the following:
- A CI pipeline with a Build stage.
- A Git Personal Access Token \(PAT\) with read/write permissions to the repository, stored as a [Harness secret](../../../../harness-platform/use-harness-platform/secrets.md).
- A container registry connector that can pull the plugin image, if your build infrastructure requires one.

## Use the git-revert-commit pluginDirect link to heading(use-the-git-revert-commit-plugin)

The following example shows a **Plugin** step that reverts a Git commit based on the commit SHA in the pipeline context:

```
- step:
  type: Plugin
  name: Git Revert Commit
  identifier: git_revert_commit
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: plugins/git-revert-commit:linux-amd64
   settings:
    git_pat: <+secrets.getValue("YOUR_GIT_PAT_SECRET")>
    commit_sha: <+codebase.commitSha>
    create_revert_branch: "true"
```
The plugin requires a Git PAT with read/write permissions to the repository.

Go to [plugin README](https://github.com/harness-community/drone-git-revert-commit/blob/main/README.md) for information on configuration options.

[This guide](../../../../continuous-integration/troubleshooting-and-resources/tutorials-and-code-samples/security/git-revert-from-pr.md) shows how to use a similar script to revert a commit from a PR based on security scan results.

## Next stepsDirect link to heading(next-steps)
- [Configure codebase](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md): Define the Git repository that your pipeline clones.
- [CI codebase variables reference](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/built-in-cie-codebase-variables-reference.md): Reference Git codebase attributes, such as `<+codebase.commitSha>`, with built-in expressions.

| [Previous Clone a subdirectory](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/clone-subdirectory.md) | [Next SCM status checks](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/scm-status-checks.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

If you wish to revert a pull request in a Git repository if the changes cause problems, introduce bugs, or become unnecessary. Harness CI supports native git revert through the [drone-git-revert-commit plugin](https://github.com/harness-community/drone-git-revert-commit). The plugin simplifies the process compared to running manual git commands in a **Run** step.