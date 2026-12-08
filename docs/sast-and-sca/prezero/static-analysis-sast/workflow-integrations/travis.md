---
title: "travis"
path: /sast-and-sca/prezero/static-analysis-sast/workflow-integrations/travis.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
## PrerequisitesDirect link to heading(prerequisites)

This tutorial assumes that you have:
- [Set up Travis](https://docs.travis-ci.com/user/tutorial/) to build your apps
- [Set up Qwiet AI by Harness](../../../../sast-and-sca/getting-started/quickstart/setup.md) onto your Bamboo server

## Integration optionsDirect link to heading(integration-options)

There are two ways you can integrate Qwiet into your Travis builds:
1. Configuring the YAML file
2. Customizing the container

### Option 1: Configuring the YAML fileDirect link to heading(option-1-configuring-the-yaml-file)

With both the hosted and the on-prem versions of Travis, you can [configure the **travis.yaml** file](https://docs.travis-ci.com/user/customizing-the-build) to run Qwiet. The following YAML sample shows how you can modify the config file to obtain Qwiet, authenticate with Qwiet account, and run the code analysis process:

```
language: java
dist: trusty

install:
 - curl https://cdn.shiftleft.io/download/sl > /usr/local/bin/sl && chmod a+rx /usr/local/bin/sl
script:
 - <run your tests/tasks>
after_script:
 - sl analyze
```
### AuthenticationDirect link to heading(authentication)

Set an [environment variable](https://docs.travis-ci.com/user/environment-variables/#defining-encrypted-variables-in-travisyml) with your CI config token instead of explicitly providing it in your config script.

When running in a production environment, we recommend using a CI token as the access token. You can [create your CI token](../../../../sast-and-sca/prezero/integrations/tokens.md) in the Qwiet Dashboard.

Please note that the presence of any set environment variables will override those in a configuration file.

### Option 2: Customizing the containerDirect link to heading(option-2-customizing-the-container)

With the on-prem versions of Travis, you can customize the container to run Qwiet.

Each Travis build uses a Docker container. You can modify the build containers to install and run Qwiet by [editing the Dockerfile](https://docs.travis-ci.com/user/enterprise/build-images/#Customizing-build-images).

| [Previous TeamCity](../../../../sast-and-sca/prezero/static-analysis-sast/workflow-integrations/teamcity.md) | [Next Bitbucket](../../../../sast-and-sca/prezero/static-analysis-sast/workflow-integrations/bitbucket.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows you how to integrate Qwiet AI by Harness into your Travis workflow to provide automated code analysis.