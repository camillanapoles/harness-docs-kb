---
title: "circleci"
path: /sast-and-sca/prezero/static-analysis-sast/workflow-integrations/circleci.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
## PrerequisitesDirect link to heading(prerequisites)

This tutorial assumes that you have:
- Successfully [set up CircleCI](https://circleci.com/docs/2.0/getting-started/#section=getting-started) to build your application
- [Set up Qwiet AI by Harness](../../../../sast-and-sca/getting-started/quickstart/setup.md) onto the host where CircleCI installed.

## Step 1: Create your environment variablesDirect link to heading(step-1-create-your-environment-variables)

On the host where you've installed Qwiet AI by Harness, create an [environment variable](https://circleci.com/docs/2.0/env-vars/#setting-an-environment-variable-in-a-project) containing authentication information for Qwiet. Name this variable `SHIFTLEFT_ACCESS_TOKEN`, and set its value to [the CI token you create using the Qwiet dashboard](../../../../sast-and-sca/prezero/integrations/tokens.md).

## Step 2: Update your config fileDirect link to heading(step-2-update-your-config-file)

To integrate Qwiet AI by Harness into your CircleCI workflow, you must edit the [.circleci/config.yml](https://circleci.com/docs/2.0/configuration-reference/) file.

For example, you could add the following to the [`steps` portion of your config file](https://circleci.com/docs/2.0/configuration-reference/#steps) to build and analyze a Java application:

```bash
steps:
  - run:
    name: Build the application and analyze
    command: |
      # build the application
      mvn clean package
      # create a directory for Qwiet and move the JAR file in
      mkdir -p /tmp/workspace/target
      mv target/hello-shiftleft-0.0.1.jar /tmp/workspace/target/
      # download Qwiet and move
      curl https://cdn.shiftleft.io/download/sl > /usr/local/bin/sl && chmod a+rx /usr/local/bin/sl
      # run code analysis
      sl analyze --wait --tag branch=$CIRCLE_BRANCH --app <YOUR_APP> /tmp/workspace/target/<PATH_TO_JAR_OR_WAR>
```
| [Previous Jenkins](../../../../sast-and-sca/prezero/static-analysis-sast/workflow-integrations/jenkins.md) | [Next Docker](../../../../sast-and-sca/prezero/static-analysis-sast/workflow-integrations/docker.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows you how to integrate Qwiet AI by Harness into your CircleCI workflow to provide automated code analysis.