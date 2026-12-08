---
title: "cloud"
path: /harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/cloud.md
depth: 6
in_degree: 1
out_degree: 2
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to deploy with ECS, Google Cloud Run, and Azure Functions
- How to use AWS CDK, AWS SAM, and Serverless Framework steps

## ECS blue-green deploymentDirect link to heading(ecs-blue-green-deployment)

Multiple steps for ECS blue-green workflows. These steps work together to enable zero-downtime deployments on Amazon ECS using either target group swap or traffic shift strategies.

Step Template ID

Version

Description

`ecsBluegreenDeployStep`

v1.0.0

Executes ECS blue-green deployment

`ecsBluegreenDeployWithSwapStrategy`

Blue-green with target group swap

`ecsBluegreenDeployWithTrafficShiftStrategy`

Blue-green with traffic shift

`ecsBluegreenRollbackStep`

Rollback ECS blue-green deployment

`ecsBluegreenSwapTargetGroupsStep`

Swap target groups

`ecsBluegreenTrafficShiftStep`

Shift traffic between deployments

`ecsBluegreenTrafficShiftRollbackStep`

Rollback traffic shift

**Key inputs \(deploy step\):**

Input

Type

Required

`connector`

connector \(AWS\)

Yes

AWS connector

`cluster`

string

ECS cluster name

`region`

AWS region

`task_def_mode`

select

`Task Definition` or `Task Definition ARN`

`task_def`

Path to task definition or ARN

`service_def`

Path to service definition

`log_level`

No

ECS blue-green supports two deployment patterns: **Target Group Swap** \(deploys to a staging target group, then swaps the production and staging target groups\) and **Traffic Shift** \(gradually shifts traffic from old to new deployment using weighted target groups\).
* * *

## ECS run taskDirect link to heading(ecs-run-task)

**Template:** `ecsRunTaskStep@1.0.2`

Execute a one-off ECS task \(not a long-running service\).

ECS cluster

Task definition path
* * *

## Google Cloud RunDirect link to heading(google-cloud-run)

Four steps for Google Cloud Run operations including service deployment, rollback, traffic management, and job execution.

`googleCloudRunDeploy`

Deploy Cloud Run service

`googleCloudRunRollback`

Rollback Cloud Run service

`googleCloudRunTrafficShift`

Shift traffic between revisions

`googleCloudRunJob`

Execute Cloud Run job

connector \(GCP\)

GCP connector

GCP region

`project`

GCP project

`manifest`

Service manifest path

`image`

Container image \(default: from artifact\)

`cmd_options`

Command options \(e.g., `--port=8080`\)

`cmd_timeout`

Command timeout \(default: `10m`\)
* * *

## Azure functionsDirect link to heading(azure-functions)

Three steps for Azure Function deployments supporting both ZIP and container-based deployment models.

`azureFunctionDeployStep`

Deploy Azure Function \(ZIP or Container\)

`azureFunctionRollbackStep`

Rollback Azure Function

`azureFunctionDeployStrategy`

Managed deployment strategy

`infra`

connector \(Azure\)

Azure infrastructure connector

`artifact`

Artifact connector \(Azure, Docker, Nexus, Artifactory\)

`app`

Function app name

`slot`

Deployment slot

`cmd`

Command type \(`deploy` or `rollback`\)

`deploy_type`

`ZIP` or `CONTAINER`
* * *

## AWS CDKDirect link to heading(aws-cdk)

Two steps for AWS Cloud Development Kit infrastructure deployments supporting multiple programming languages.

`awsCdkDeployStep`

v1.0.1

Deploy infrastructure with AWS CDK

`awsCdkDestroyStep`

Destroy AWS CDK infrastructure

`tech_stack`

Language \(`java`, `go`, `dotnet`, `python`\)

`bootstrap`

boolean

Execute CDK bootstrap

`diff`

Execute CDK diff

`synth`

Execute CDK synth only

`app_params`

array

CDK app parameters

`stacks`

Stack names
* * *

## AWS SAMDirect link to heading(aws-sam)

Two steps for AWS Serverless Application Model workflows covering both build and deploy phases.

Phase

`awsSamBuildStep`

Build

Build SAM package

`awsSamDeployStep`

Deploy

Deploy SAM package

`awsSamDeployStrategy`

Managed SAM deployment strategy
* * *

## Serverless FrameworkDirect link to heading(serverless-framework)

Three steps for Serverless Framework deployments covering packaging, deployment, and rollback workflows.

`serverlessPackageStep`

Create Serverless package

`serverlessDeployStep`

Deploy Serverless package

`serverlessRollbackStep`

Rollback deployment

`serverlessDeployStrategy`

Managed strategy with rollback

`stage`

Serverless stage

`path`

Path to `serverless.yaml`

`work_dir`

Working directory

`client_path`

CLI path \(default: `serverless`\)

`timeout`

`stack`

Get stack details only

**Managed deploy strategy**

For serverless deployments, consider using the managed strategy \(`serverlessDeployStrategy`\) which automatically includes rollback support in case of deployment failures.

## Next stepsDirect link to heading(next-steps)
- Go to [Step library](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/steps.md) to browse the other step categories.
- Go to [Step YAML reference](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps.md) to review the common step properties.

Last updated 5 days ago

Was this helpful?
ecs-bluegreen-deploy.yaml

```
steps:
 - name: ECS Blue-Green Deploy
  uses: ecsBluegreenDeployStep@1.0.0
  with:
   connector: account.aws_prod
   cluster: my-ecs-cluster
   region: us-east-1
   task_def: ecs/task-definition.json
   service_def: ecs/service-definition.json
```
ecs-run-task.yaml

```
steps:
 - name: Run Migration
  uses: ecsRunTaskStep@1.0.2
  with:
   connector: account.aws
   cluster: my-cluster
   region: us-east-1
   task_def: ecs/migration-task.json
```
cloudrun-deploy.yaml

```
steps:
 - name: Deploy to Cloud Run
  uses: googleCloudRunDeploy@1.0.0
  with:
   connector: account.gcp
   region: us-central1
   project: my-gcp-project
   manifest: cloudrun/service.yaml
   image: gcr.io/my-project/myapp:latest
```
azure-function-deploy.yaml

```
steps:
 - name: Deploy Azure Function
  uses: azureFunctionDeployStep@1.0.0
  with:
   infra: account.azure
   artifact: account.acr
   app: my-function-app
   slot: production
   deploy_type: CONTAINER
```
aws-cdk-deploy.yaml

```
steps:
 - name: CDK Deploy
  uses: awsCdkDeployStep@1.0.1
  with:
   tech_stack: python
   connector: account.aws
   region: us-east-1
   stacks:
    - MyApiStack
    - MyDatabaseStack
```
aws-sam-deploy.yaml

```
steps:
 - name: SAM Build
  uses: awsSamBuildStep@1.0.1
  with:
   connector: account.aws
   region: us-east-1
 - name: SAM Deploy
  uses: awsSamDeployStep@1.0.1
  with:
   connector: account.aws
   region: us-east-1
   stack_name: my-sam-stack
```
serverless-deploy.yaml

```
steps:
 - name: Serverless Deploy
  uses: serverlessDeployStep@1.0.1
  with:
   connector: account.aws
   region: us-east-1
   stage: production
   path: serverless/serverless.yaml
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness New Experience provides native deployment steps for major cloud services including AWS ECS, Google Cloud Run, Azure Functions, AWS CDK, AWS SAM, and Serverless Framework. Each step is containerized and versioned.