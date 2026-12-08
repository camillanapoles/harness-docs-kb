---
title: "gitlfs"
path: /continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/gitlfs.md
depth: 4
in_degree: 1
out_degree: 8
images_b64: 0
---
## What you will learn in this topicDirect link to heading(what-you-will-learn-in-this-topic)

By the end of this topic, you will learn how to:
- Install the Git LFS client in a **Run** step.
- Run `git lfs` commands, such as `git lfs clone`, in a **Run** step.
- View Git LFS logs for a pipeline run.

## Before you beginDirect link to heading(before-you-begin)

Before you use Run step to install Git LFS, make sure you have:
- Familiarity with Git LFS and repositories that you already configured for LFS.
- A [CI pipeline](../../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md).

## Install the Git LFS clientDirect link to heading(install-the-git-lfs-client)

Use a **Run** step to install the Git LFS client into the build workspace.
- With self-managed build infrastructures, if the client is already installed on your host machine, go to .
- With Harness Cloud build infrastructure, Harness Cloud runners already include a version of Git LFS. Go to [Use Harness Cloud build infrastructure](../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/use-harness-cloud-build-infrastructure.md) for Harness Cloud image specs. To use a different version, install it with a **Run** step. Otherwise, go to .
1. In your pipeline's **Build** stage, add a **Run** step.
2. Enter a **Name** and an optional **Description**.
3. Depending on the build infrastructure, specify a **Container Registry** connector, such as a Docker connector, and an **Image**, such as `curlimages/curl:latest`. Go to [Use Run steps](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) for when these settings are required and how to specify images.
4. For **Shell**, select **Sh**.
5. In the **Command** field, enter commands that get the [Git LFS Package Cloud repo](https://packagecloud.io/github/git-lfs) and install the package for your platform. For example, these commands install Git LFS 3.3.0 on Debian:
For information about these commands, select **Install** next to the relevant package on the [Git LFS Package Cloud repo](https://packagecloud.io/github/git-lfs), or go to [Installing Git LFS](https://github.com/git-lfs/git-lfs#installing) in the Git LFS documentation.
6. Select **Apply Changes** to save the step, and then select **Save** to save the pipeline.

In your `CI` stage, add a `Run` step with the following settings:
- `type: Run`
- `name`: Enter a name for the step, such as `install gitlfs`.
- `identifier`: Enter an ID for the step, such as `install_gitlfs`.
- `connectorRef` and `image`: Depending on the build infrastructure, specify a `connectorRef`, such as a Docker connector, and an `image`, such as `curlimages/curl:latest`. Go to [Use Run steps](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) for when these settings are required and how to specify images.
- `shell: Sh`
- `command`: Enter commands that get the [Git LFS Package Cloud repo](https://packagecloud.io/github/git-lfs) and install the package for your platform. For information about these commands, select **Install** next to the relevant package on the [Git LFS Package Cloud repo](https://packagecloud.io/github/git-lfs), or go to [Installing Git LFS](https://github.com/git-lfs/git-lfs#installing) in the Git LFS documentation.

For example, this step installs Git LFS 3.3.0 on Debian:

## Run git lfs commandsDirect link to heading(run-git-lfs-commands)

Use a **Run** step to run `git lfs` commands, such as `git lfs clone`. The `git lfs clone` command uses the format `git lfs clone [git clone options] <repository> [<directory>]` and supports the same options as `git clone`.

Go to the [Git LFS documentation](https://github.com/git-lfs/git-lfs/tree/main/docs) for `git lfs` commands, including `git lfs clone`.
1. In your pipeline's **Build** stage, add a **Run** step.
2. Enter a **Name** and an optional **Description**.
3. Depending on the build infrastructure, specify a **Container Registry** connector, such as a Docker connector, and an **Image**, such as `alpine:latest`. Go to [Use Run steps](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) for when these settings are required and how to specify images.
4. For **Shell**, select **Sh**.
5. In the **Command** field, enter your `git lfs` command as you would on the command line. For example:
6. Select **Apply Changes** to save the step, and then select **Save** to save the pipeline.
- `type: Run`
- `name`: Enter a name for the step, such as `git lfs clone`.
- `identifier`: Enter an ID for the step, such as `git_lfs_clone`.
- `connectorRef` and `image`: Depending on the build infrastructure, specify a `connectorRef`, such as a Docker connector, and an `image`, such as `alpine:latest`. Go to [Use Run steps](../../../../continuous-integration/use-harness-ci/use-harness-ci/run-step-settings.md) for when these settings are required and how to specify images.
- `shell: Sh`
- `command`: Enter your `git lfs` command as you would on the command line.

For example, this step runs `git lfs clone`. The example omits `connectorRef` and `image` because the build infrastructure does not require them.

## View Git LFS logsDirect link to heading(view-git-lfs-logs)

Save and run your pipeline. While the build runs, you can view the step logs on the [Build details page](../../../../continuous-integration/use-harness-ci/use-harness-ci/viewing-builds.md).

## Next stepsDirect link to heading(next-steps)
- : Set **Download LFS Files** to download Git LFS files when the pipeline clones your codebase.
- [Git Clone step in CI](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/git-clone-step.md): Clone a repository into the stage's workspace.

| [Previous SCM status checks](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/scm-status-checks.md) | [Next CI codebase variables reference](../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/built-in-cie-codebase-variables-reference.md) |

Last updated 1 month ago

Was this helpful?
```bash
curl -s https://packagecloud.io/install/repositories/github/git-lfs/script.deb.sh | sudo bash
sudo apt-get install git-lfs=3.3.0
```
```bash
       - step:
         type: Run
         name: install gitlfs
         identifier: install_gitlfs
         spec:
          connectorRef: account.harnessImage ## Specify a container registry connector, if required.
          image: curlimages/curl:latest ## Specify an image, if required.
          shell: Sh
          command: |- ## Use commands for your platform.
           curl -s https://packagecloud.io/install/repositories/github/git-lfs/script.deb.sh | sudo bash
           sudo apt-get install git-lfs=3.3.0
```
```
git lfs clone harness/developer-hub
```
```
       - step:
         type: Run
         name: git lfs clone
         identifier: git_lfs_clone
         spec:
          shell: Sh
          command: |-
           git lfs clone harness/developer-hub
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The [Git Large File Storage \(LFS\)](https://git-lfs.com/) client is an extension for versioning large files, such as audio, video, datasets, and graphics. To run `git lfs` commands, such as `git lfs clone`, in Harness CI, use **Run** steps to install the Git LFS client and run the commands.