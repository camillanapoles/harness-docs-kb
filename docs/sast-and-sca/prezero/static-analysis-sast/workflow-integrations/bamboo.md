---
title: "bamboo"
path: /sast-and-sca/prezero/static-analysis-sast/workflow-integrations/bamboo.md
depth: 4
in_degree: 3
out_degree: 4
images_b64: 0
---
## PrerequisitesDirect link to heading(prerequisites)

This tutorial assumes that you have:
- [Installed Bamboo](https://confluence.atlassian.com/bamboo/bamboo-installation-guide-289276785.md)
- [Set up Qwiet AI by Harness](../../../../sast-and-sca/getting-started/quickstart/setup.md) onto your Bamboo server

## Step 1: Create your environment variablesDirect link to heading(step-1-create-your-environment-variables)

Log into your Bamboo server using an account that has administrator privileges.

Create the following environment variables containing authentication information for Qwiet:

**Variable**

**Value**

`SHIFTLEFT_ACCESS_TOKEN`

Your Access Token

When running in a production environment, we recommend using a CI token as the access token. You can [create your CI token](../../../../sast-and-sca/prezero/integrations/tokens.md) in the Qwiet Dashboard.

Please note that the presence of any set environment variables will override those in a configuration file.

## Step 2: Create a script to run Qwiet AI by HarnessDirect link to heading(step-2-create-a-script-to-run-qwiet-ai-by-harness)

Provide Bamboo instructions on running Qwiet AI by Harness by [creating a shell script](https://confluence.atlassian.com/bamboo/script-289277046.md) containing task running information.

You will be asked to provide values for the following parameters when creating the script:

**Parameter**

Task description

`SL Analyze` \(or similar\)

Script body

`/usr/local/bin/sl analyze` or `/usr/local/bin/sl analyze - -cpg`

Working sub directory

`<path to where your build project packages>`

Ensure that the script called to run Qwiet AI by Harness is the last build task listed since it should run after all of your other Bamboo tasks.

| [Previous Azure DevOps](../../../../sast-and-sca/prezero/static-analysis-sast/workflow-integrations/azure-devops.md) | [Next Jenkins](../../../../sast-and-sca/prezero/static-analysis-sast/workflow-integrations/jenkins.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This article shows you how to integrate Qwiet AI by Harness into your Bamboo workflow to provide automated code analysis.