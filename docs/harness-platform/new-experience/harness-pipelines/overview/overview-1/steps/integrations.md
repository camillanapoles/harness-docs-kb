---
title: "integrations"
path: /harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/integrations.md
depth: 6
in_degree: 1
out_degree: 9
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to call external systems with HTTP, Email, Jira, ServiceNow, Jenkins, and Bamboo steps
- How to run commands remotely with SSH and WinRM steps
- How to configure the AI Verify step

## HTTP stepDirect link to heading(http-step)

**Template:** `httpStep@1.0.0` · Module: CD/Custom

Execute HTTP requests with support for all methods, custom headers, mTLS authentication, response validation using CEL expressions, and output variable extraction. Runs in `harnessdev/harness-http:0.0.1`.

Input

Type

Required

Description

`url`

string

Yes

URL for the HTTP request

`method`

select

Yes \(default: `GET`\)

HTTP method \(`GET`, `POST`, `PUT`, `DELETE`, `PATCH`, `HEAD`, `OPTIONS`, `TRACE`, `CONNECT`\)

`headers`

string \(textarea\)

No

HTTP headers as JSON \(e.g., `{"Content-Type":"application/json"}`\)

`body`

Request body content

`body_file`

Path to file containing body

`work_dir`

Working directory \(default: workspace\)

`assertion`

CEL expression for validation \(e.g., `response.code == 200`\)

`output_vars`

JSON mapping for output variables

`env_vars`

key-value-pairs

Environment variables

`client_cert`

string \(secret\)

Client certificate for mTLS

`client_key`

Private key for mTLS

`skip_verify`

boolean

No \(default: `false`\)

Skip SSL/TLS verification

`proxy`

HTTP/HTTPS proxy URL

`disable_redirect`

Disable redirect following

`log_level`

No \(default: `debug`\)

**CEL expression support**

The HTTP step uses CEL \(Common Expression Language\) for response assertions and output variable extraction. Use `response.code` for status code, `response.body` for parsed JSON body, and `response.headers` for response headers.
* * *

## Email stepDirect link to heading(email-step)

**Template:** `email@1.0.0` · Module: CD

Send email notifications to recipients and user groups. Runs in `harnessdev/email:0.0.1`.

`email_ids`

Primary recipient email addresses

`subject`

Email subject line

Email message content

`cc_email_ids`

CC email addresses

`to_user_groups`

Primary recipient user groups

`cc_user_groups`

`smtp_config`

SMTP configuration

`attachments`

list

Email attachments

No \(default: `info`\)
* * *

## Jira integration stepsDirect link to heading(jira-integration-steps)

Three integration steps for creating, updating, and approving via Jira issues.

Go to [Jira create step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/jira-create.md), [Jira update step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/jira-update.md), and [Jira approval step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals/jira-approval.md) for the configuration details of each step.

Step

Template ID

Version

`jiraCreate`

1.0.0

Create a new Jira issue

`jiraUpdate`

Update an existing Jira issue

`jiraApproval`

Approve or reject via Jira issue

**Key inputs \(create step\):**

`connector`

connector \(Jira\)

Jira connector

`project`

Jira project key \(e.g., `PROJ`\)

`issue_type`

Issue type \(`Story`, `Bug`, `Task`, etc.\)

`fields`

Additional fields to set
* * *

## ServiceNow integration stepsDirect link to heading(servicenow-integration-steps)

Four integration steps for creating, updating, approving, and importing records via ServiceNow.

Go to [ServiceNow create step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/servicenow-create.md), [ServiceNow update step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/servicenow-update.md), [ServiceNow import set step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/ticketing/servicenow-import-set.md), and [ServiceNow approval step](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/approvals/service-now-approval.md) for the configuration details of each step.

`serviceNowCreate`

Create a ServiceNow ticket

`serviceNowUpdate`

Update an existing ticket

`serviceNowApproval`

Approve or reject via ServiceNow

ServiceNow Import Set

Import a set of records
* * *

## Jenkins buildDirect link to heading(jenkins-build)

**Template:** `jenkinsBuild@1.0.0` · Module: CI

Execute a Jenkins job and monitor its progress.

connector \(Jenkins\)

Jenkins connector

`job`

Jenkins job name/path

`params`

Job parameters
* * *

## Bamboo buildDirect link to heading(bamboo-build)

**Template:** `bambooBuild@1.0.0` · Module: CI

Execute a Bamboo plan and monitor its progress.

connector \(Bamboo\)

Bamboo connector

`plan`

Bamboo plan key

Build parameters
* * *

## SSH stepDirect link to heading(ssh-step)

**Template:** `ssh@1.0.0` · Module: CD

Execute a shell script on a remote host using SSH. Runs in `harnessdev/ssh:0.0.1`.

`host`

Target SSH host/IP

`script`

Shell script to execute

`port`

integer

No \(default: `22`\)

SSH port

Remote working directory

`out_vars`

Output variables to capture

`secret_out_vars`

Secret output variables

`script_timeout`

No \(default: `30m`\)

Execution timeout
* * *

## WinRM stepDirect link to heading(winrm-step)

**Template:** `winrm@1.0.0` · Module: CD

Execute a PowerShell script on a remote Windows host using WinRM.

Target WinRM host

PowerShell script to execute

No \(default: `5985`\)

WinRM port

Output variables

Timeout
* * *

## AI Verify stepDirect link to heading(ai-verify-step)

**Template:** `aiVerifyStep@2.0.0` · Module: CV

AI-based verification for continuous deployment with intelligent anomaly detection and log analysis. Supports multiple health source types including Datadog Metrics, Dynatrace Grail Logs, and generic log sources. Uses a matrix strategy to run verification across all configured health sources.

`health_sources`

array

Health source identifiers to verify

`duration`

Yes \(default: `5`\)

Verification duration in minutes

`sensitivity`

Yes \(default: `Medium`\)

Anomaly detection sensitivity \(`Low`, `Medium`, `High`\)

`fail_no_data`

No \(default: `true`\)

Fail if no analysis data

`fail_metric`

Fail if any metric has no analysis

`control_regex`

Regex for control nodes \(e.g., `.*primary.*`\)

`test_regex`

Regex for test nodes \(e.g., `.*canary.*`\)

`baseline_end`

End time of pre-deployment analysis window

`verify_start`

Start time of post-deployment analysis window

`context`

Natural language context for monitoring

`service`

Service identifier \(default: from context\)

`env`

Environment identifier

`infra`

Infrastructure identifier

**Verification workflow:** \(1\) Maps health sources to appropriate data collection plugins \(Datadog, Dynatrace, etc.\). \(2\) Runs data collection in parallel using matrix strategy across health sources. \(3\) Compares baseline \(pre-deployment\) metrics with verification \(post-deployment\) metrics. \(4\) Uses AI to detect anomalies and analyze logs. \(5\) Reports pass/fail based on sensitivity configuration.

**Health source plugin selection**

AI Verify automatically selects the appropriate data collection plugin based on your health source type. Datadog Metrics uses the metrics plugin, Dynatrace Grail uses the log plugin, and other sources use the default log analysis plugin.

## Next stepsDirect link to heading(next-steps)
- Go to [Step library](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/steps.md) to browse the other step categories.
- Go to [Step YAML reference](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps.md) to review the common step properties.

Last updated 4 days ago

Was this helpful?
http-get.yaml

```
steps:
 - name: Health Check
  uses: httpStep@1.0.0
  with:
   url: https://api.example.com/health
   method: GET
   assertion: response.code == 200
```
http-post.yaml

```
steps:
 - name: Create Resource
  uses: httpStep@1.0.0
  with:
   url: https://api.example.com/resources
   method: POST
   headers: '{"Content-Type":"application/json","Authorization":"Bearer ${{ secrets.api_token }}"}'
   body: '{"name":"new-resource","type":"production"}'
   assertion: response.code == 201
   output_vars: '{"resource_id":"response.body.id"}'
```
http-mtls.yaml

```
steps:
 - name: Secure API Call
  uses: httpStep@1.0.0
  with:
   url: https://internal-api.example.com/data
   method: GET
   client_cert: ${{ secrets.client_cert }}
   client_key: ${{ secrets.client_key }}
```
email-example.yaml

```perl
steps:
 - name: Notify Team
  uses: email@1.0.0
  with:
   email_ids: "team@example.com,lead@example.com"
   subject: "Deployment Complete - ${{ pipeline.name }}"
   body: |
    Pipeline ${{ pipeline.name }} has completed successfully.
    Environment: ${{ environment.name }}
    Build: ${{ pipeline.seq_id }}
```
jira-create.yaml

```
steps:
 - name: Create Bug Ticket
  uses: jiraCreate@1.0.0
  with:
   connector: account.jira
   project: PROJ
   issue_type: Bug
   fields:
    summary: "Deployment failed - ${{ pipeline.name }}"
    description: "Pipeline execution ${{ pipeline.execution_id }} failed."
    priority: High
```
jira-approval.yaml

```
steps:
 - name: Jira Approval
  uses: jiraApproval@1.0.0
  with:
   connector: account.jira
   issue_key: ${{ inputs.jira_ticket }}
   approval_criteria:
    status: Approved
```
servicenow-create.yaml

```
steps:
 - name: Create Change Request
  uses: serviceNowCreate@1.0.0
  with:
   connector: account.servicenow
   table: change_request
   fields:
    short_description: "Deploy ${{ service.name }} to production"
    category: Software
    priority: "2"
```
jenkins-build.yaml

```
steps:
 - name: Trigger Jenkins Build
  uses: jenkinsBuild@1.0.0
  with:
   connector: account.jenkins
   job: my-project/main
   params:
    BRANCH: main
    DEPLOY_ENV: staging
```
bamboo-build.yaml

```
steps:
 - name: Trigger Bamboo Build
  uses: bambooBuild@1.0.0
  with:
   connector: account.bamboo
   plan: PROJ-PLAN
```
ssh-deploy.yaml

```bash
steps:
 - name: Deploy to Server
  uses: ssh@1.0.0
  with:
   host: 10.0.1.100
   port: 22
   script: |
    cd /opt/app
    docker pull myorg/myapp:latest
    docker-compose up -d
   env_vars:
    APP_VERSION: ${{ pipeline.seq_id }}
   out_vars:
    deploy_status: DEPLOY_STATUS
   script_timeout: 10m
```
winrm-deploy.yaml

```bash
steps:
 - name: Deploy to Windows
  uses: winrm@1.0.0
  with:
   host: 10.0.1.200
   script: |
    Stop-Service -Name "MyApp"
    Copy-Item "\\share\builds\latest\*" "C:\MyApp\" -Recurse
    Start-Service -Name "MyApp"
   script_timeout: 15m
```
ai-verify.yaml

```
steps:
 - name: AI Verification
  uses: aiVerifyStep@2.0.0
  with:
   health_sources:
    - datadog_metrics_prod
    - dynatrace_logs_prod
   duration: "10"
   sensitivity: Medium
   context: "Verify new deployment has no performance regression"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness New Experience provides integration steps for HTTP requests, notifications, ticketing systems, CI tools, remote execution, and AI-based verification. These steps enable pipelines to interact with external systems and services.