---
title: "download-manifests"
path: /continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/download-manifests.md
depth: 5
in_degree: 3
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- What the Download Manifests step does
- How to find the directory where Harness downloads the manifests
* * *

## Before you beginDirect link to heading(before-you-begin)
- A [Serverless service](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/serverless-services.md) with a manifest.
- A containerized step group. Go to to set one up.
* * *

## Example logDirect link to heading(example-log)

Example: Log of a Download Manifest step

```bash
[DEBUG] setting default home directory
+ git init
hint: Using 'master' as the name for the initial branch. This default branch name
hint: is subject to change. To configure the initial branch name to use in all
hint: of your new repositories, which will suppress this warning, call:
hint:
hint: 	git config --global init.defaultBranch <name>
hint:
hint: Names commonly chosen instead of 'master' are 'main', 'trunk' and
hint: 'development'. The just-created branch can be renamed via this command:
hint:
hint: 	git branch -m <name>
Initialized empty Git repository in /harness/iden/.git/
+ git remote add origin https://github.com/**************/manifest.git
+ set +x
+ git fetch --depth=50 origin +refs/heads/main:
From https://github.com/**************/manifest
 * branch      main    -> FETCH_HEAD
 * [new branch]   main    -> origin/main
+ git checkout -b main origin/main
Switched to a new branch 'main'
branch 'main' set up to track 'origin/main'.
+ exit 0
```
**Artifact download**

Each step downloads the artifact. The default value is `true` for all the steps. To stop a Serverless step from downloading it, set the environment variable `PLUGIN_DOWNLOAD_ARTIFACT` to `false` in that step.
* * *

## Serverless directory pathDirect link to heading(serverless-directory-path)

After the Download Manifests step, use the expression `<+serverlessV2.serverlessDirectoryPath>` to get the directory where Harness downloaded the manifest.

For example, you can add a [Run](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/containerized-steps/run-step.md) or [Shell Script](../../../../../continuous-delivery/use-continuous-delivery/cd-building-blocks/cd-steps/utilities/shell-script-step.md) step with this script:

**Manifest directory path**

This is a containerized step, and each step acts like a pod. So the path of the directory that holds your manifest looks like `/harness/Manifest identifier/Folder Path`. If your manifest identifier is `m1` in your service YAML, use the expression `<+manifests.m1.identifier>` to access your manifest identifier. Use the expression `<+manifests.m1.store.folderPath>` to access the folder path that you defined in your manifest.
* * *

## Next stepsDirect link to heading(next-steps)
- Go to [Serverless Prepare Rollback step](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-prepare-rollback.md) to capture the CloudFormation stack state.

| [Previous Common settings for containerized steps](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/containerized-step-settings.md) | [Next Serverless Prepare Rollback](../../../../../continuous-delivery/use-continuous-delivery/deploy-services-on-different-platforms/serverless/step-library/serverless-prepare-rollback.md) |

Last updated 20 hours ago

Was this helpful?
```
cd <+serverlessV2.serverlessDirectoryPath>
pwd
exit 1
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Download Manifests step starts a Git clone step for each manifest in the Harness service. You add the service in the **Service** section of the stage.