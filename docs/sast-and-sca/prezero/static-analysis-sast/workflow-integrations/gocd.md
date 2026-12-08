---
title: "gocd"
path: /sast-and-sca/prezero/static-analysis-sast/workflow-integrations/gocd.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
## PrerequisitesDirect link to heading(prerequisites)

This tutorial assumes that you have:
- [Installed GOCD](https://docs.gocd.org/current/installation/installing_go_server.md)
- [Set up Qwiet AI by Harness](../../../../sast-and-sca/getting-started/quickstart/setup.md) onto your GoCD server

## Step 1: Create your environment variablesDirect link to heading(step-1-create-your-environment-variables)

Log into your GoCD server using an account that has administrator privileges.

Create the following [environment variables](https://docs.gocd.org/current/faq/dev_use_current_revision_in_build.md#setting-variables-on-an-environment) containing authentication information for Qwiet:

**Variable**

**Value**

`SHIFTLEFT_ACCESS_TOKEN`

Your Access Token

When running in a production environment, we recommend using a CI token as the access token. You can [create your CI token](../../../../sast-and-sca/prezero/integrations/tokens.md) in the Qwiet Dashboard.

Please note that the presence of any set environment variables will override those in a configuration file.

## Step 2: Add Qwiet to the agent imageDirect link to heading(step-2-add-qwiet-to-the-agent-image)

To provide instructions for running Qwiet to your GoCD agent image, navigate to the image you want to modify and use the editor to add the following shell script:

```bash
#!/bin/sh
/usr/local/bin/sl analyze
```
Be sure to check this shell file in your project's repository.

### Step 3: Configure your buildDirect link to heading(step-3-configure-your-build)

Once you've checked in the shell script you created in Step 2, you'll need to configure your build. To do so, pen up your project and go to the project's **Settings**.

Under the **Stages** tab, click **Add New Stage** and set the following parameters:

**Parameter**

Stage Name

`SL Analyze`

Trigger Type

**On Success**

Job Name

Task Type

`More`

Command

`/bin/sh`

Arguments

`<path-to-checked-in-script>.sh`

Working Directory

`<directory-to-built-project-packages>.sh`

Click **Save**.

| [Previous Docker](../../../../sast-and-sca/prezero/static-analysis-sast/workflow-integrations/docker.md) | [Next TeamCity](../../../../sast-and-sca/prezero/static-analysis-sast/workflow-integrations/teamcity.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows you how to integrate Qwiet AI by Harness into your GoCD workflow to provide automated code analysis.