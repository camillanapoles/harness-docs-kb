---
title: "clone-subdirectory"
path: /continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/clone-subdirectory.md
depth: 4
in_degree: 2
out_degree: 11
images_b64: 0
---
## What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will learn how to:
- Use sparse checkout with **Clone Codebase** or the **Git Clone** step to clone a subdirectory.
- Use a **Run** step to clone a subdirectory with your own `git` commands.
- Decide whether to disable **Clone Codebase**.
- Troubleshoot common issues when you clone a subdirectory.

## Before you beginDirect link to heading(before-you-begin)

Before you clone a subdirectory, make sure you have a CI pipeline with a Build stage and a [codebase](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md) that points to the repo you want to clone.

## Use sparse checkout with clone codebase or the Git clone stepDirect link to heading(use-sparse-checkout-with-clone-codebase-or-the-git-clone-step)

When you [configure a codebase](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md), you can specify a [sparse checkout](https://git-scm.com/docs/git-sparse-checkout#_internalscone_pattern_set) to clone a subdirectory instead of the entire repo. Similarly, you can use the built-in [Git Clone step](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/git-clone-step.md) to clone a subdirectory instead of the entire repo.

This feature is behind the feature flag `CI_GIT_CLONE_ENHANCED`. If it is not available in your account, contact [Harness Support](mailto:support@harness.io) to enable it.

The following example uses the `sparseCheckout` option to clone the `docs/continuous-integration` and `docs/code-repository` subdirectories from the [Harness Developer Hub](https://github.com/harness/developer-hub) code repository.

## Clone a subdirectory using a run stepDirect link to heading(clone-a-subdirectory-using-a-run-step)

You can disable the pipeline's default codebase and then run your `git` commands in a [Run](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/containerized-steps/run-step.md) step. You can also use this pattern if you need specific `git clone` arguments to clone your codebase.

This section explains how to use a **Run** step to run specific `git clone` arguments, such as `--recursive` or `sparse-checkout`, *instead of* the built-in [clone codebase](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md) or [Git Clone step](../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/containerized-steps/git-clone-step.md) functionality.

Disabling the built-in clone step removes access to some associated functionality, such as PR status updates and resolution of `<+codebase.*>` expressions.

### Determine if you need to disable clone codebaseDirect link to heading(determine-if-you-need-to-disable-clone-codebase)
- **Clone with your git commands instead of the built-in clone step:** If **Clone Codebase** is enabled, the build clones the pipeline's automatically. To skip cloning the default codebase, so that you can clone the repo with your own `git` commands.
- **Clone with your git commands and use the built-in clone step:** To clone files from another repo *in addition to* the default codebase, do not disable **Clone Codebase**. For this pattern, follow the instructions in [Clone multiple code repos in one pipeline](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/clone-and-process-multiple-codebases-in-the-same-pipeline.md) and use the **Run** step option.

### Add a run step with git commandsDirect link to heading(add-a-run-step-with-git-commands)

Add a [Run step](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) that contains your `git` commands, such as `git sparse-checkout` to clone a subdirectory instead of an entire repo.

Store tokens and passwords as [Harness secrets](../../../../harness-platform/use-harness-platform/secrets.md), and call them in your commands with variable expressions, such as `<+secrets.getValue("YOUR_TOKEN_SECRET")>`.

## Troubleshoot cloning a subdirectoryDirect link to heading(troubleshoot-cloning-a-subdirectory)

Go to the [Harness CI Knowledge Base](../../../../continuous-integration/troubleshooting-and-resources/ci-articles-and-faqs/continuous-integration-faqs.md) for more common questions and issues related to codebases.

How can I see which files I cloned in the codebase?

Add a **Run** step to the beginning of your Build stage that runs `ls -ltr`. This command returns all content that the Clone Codebase step cloned.

How do I handle authentication for git commands in a Run step?

Store authentication credentials as [secrets](../../../../docs/category/secrets/index.md), and use , such as `<+secrets.getValue("YOUR_TOKEN_SECRET")>`, to call them in your git commands.

You can also [pull credentials from a git connector that you use elsewhere in the pipeline](../../../../continuous-integration/troubleshooting-and-resources/ci-articles-and-faqs/articles/use-git-credentials-from-codebase-connector-in-ci-pipelines-run-step.md).

Can I use codebase variables when I clone a codebase in a Run step?

No. Harness resolves [codebase variables](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/built-in-cie-codebase-variables-reference.md) only for the built-in Clone Codebase functionality. Harness does not resolve these variables for git commands in **Run** steps or for repos that **Git Clone** steps clone. Go to for more information.

## Next stepsDirect link to heading(next-steps)
- [Configure codebase](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md): Configure the default codebase and its advanced settings, including **Sparse Checkout**.
- [Git Clone step in CI](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/git-clone-step.md): Clone a repository into the stage's workspace.
- [Clone multiple code repos in one pipeline](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/clone-and-process-multiple-codebases-in-the-same-pipeline.md): Clone additional repos alongside the default codebase.

| [Previous Clone multiple code repos in one pipeline](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/clone-and-process-multiple-codebases-in-the-same-pipeline.md) | [Next Revert a Git commit from a CI pipeline](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/git-revert-commit.md) |

Last updated 1 month ago

Was this helpful?
```bash
pipeline:
 name: git_clone_pipeline
 identifier: git_clone_pipeline
 projectIdentifier: default_project
 orgIdentifier: default
 tags: {}
 stages:
  - stage:
    name: clone_subdirectory_example
    identifier: clone_subdirectory_example
    description: ""
    type: CI
    spec:
     cloneCodebase: true
     caching:
      enabled: true
      paths: []
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
     execution:
      steps:
       - step:
         type: Run
         name: run_step
         identifier: run_step
         spec:
          shell: Sh
          command: ls -la docs
 properties:
  ci:
   codebase:
    connectorRef: github_connector
    repoName: harness/developer-hub
    build: <+input>
    sparseCheckout:
     - docs/continuous-integration
     - docs/code-repository
```
```
       - step:
         type: Run
         identifier: clone
         name: clone
         spec:
          shell: Sh
          command: |-
           git sparse-checkout ...
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can clone a subdirectory instead of an entire repository in a Harness CI pipeline. Use sparse checkout with the built-in clone functionality, or use a **Run** step to run your own `git` commands.