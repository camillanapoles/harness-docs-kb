---
title: "teamcity"
path: /sast-and-sca/prezero/static-analysis-sast/workflow-integrations/teamcity.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
## PrerequisitesDirect link to heading(prerequisites)

This tutorial assumes that you have:
- [Installed TeamCity](https://www.jetbrains.com/help/teamcity/installation.md)
- [Set up Qwiet AI by Harness](../../../../sast-and-sca/getting-started/quickstart/setup.md) onto your TeamCity server

## Step 1: Create your environment variablesDirect link to heading(step-1-create-your-environment-variables)

In TeamCity, [define the following environment variables](https://www.jetbrains.com/help/teamcity/configuring-build-parameters.md#ConfiguringBuildParameters-TypesofBuildParameters) containing authentication information for Qwiet:

**Variable**

**Value**

`SHIFTLEFT_ACCESS_TOKEN`

Your Access Token

When running in a production environment, we recommend using a CI token as the access token. You can [create your CI token](../../../../sast-and-sca/prezero/integrations/tokens.md) in the Qwiet Dashboard.

Please note that the presence of any set environment variables will override those in a configuration file.

## Step 2: Configure your buildDirect link to heading(step-2-configure-your-build)

Once you've defined your Qwiet authentication variables, you'll need to create a TeamCity job that executes Qwiet.

If you haven't already, log in to TeamCity and go to **Project** > **Settings** > **General Settings** > **Build Configurations**.

Next, click **Edit**. Select **Build Step** using the sidebar and click **Add build step**. This opens up the configuration window that allows you to define your new build step with the following information:

**Parameter**

**Definition**

**Runner type**

**Command Line**

**Step name**

`SL Analyze` \(or descriptive name of your choice\)

**Execute step**

**If all previous steps finished successfully**

**Working directory**

`<path-to-directory-for-built-project-pkgs`>

**Run**

**Executable with parameters**

**Command executable**

`/usr/local/bin/sl`

**Command parameters**

`analyze`

When done, save your changes.

| [Previous GoCD](../../../../sast-and-sca/prezero/static-analysis-sast/workflow-integrations/gocd.md) | [Next Travis](../../../../sast-and-sca/prezero/static-analysis-sast/workflow-integrations/travis.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows you how to integrate Qwiet AI by Harness into your TeamCity workflow to provide automated code analysis.