---
title: "git-revert-commit"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/git-revert-commit.md
depth: 5
in_degree: 3
out_degree: 3
images_b64: 0
---
### Using the git-revert-commit pluginDirect link to heading(using-the-git-revert-commit-plugin)

Here is an example of a **Plugin** step that reverts a git commit based on the commit SHA in the pipeline context:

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
The plugin requires a Git Personal Access Token \(PAT\) with read/write permissions to the repository.

For more configuration options, see the [plugin README](https://github.com/harness-community/drone-git-revert-commit/blob/main/README.md).

[This guide](../../../../../continuous-integration/new-experience/troubleshooting-and-resources/tutorials-and-code-samples/security/git-revert-from-pr.md) shows how to use a similar script to revert a commit from a PR based on security scan results.

| [Previous Clone a subdirectory](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/clone-subdirectory.md) | [Next CI codebase variables reference](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/codebase-configuration/built-in-cie-codebase-variables-reference.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You might need to revert a pull request in a Git repository if the changes cause problems, introduce bugs, or become unnecessary. Harness CI supports native git revert using the [drone-git-revert-commit plugin](https://github.com/harness-community/drone-git-revert-commit), which simplifies the process compared to running manual git commands in a **Run** step.