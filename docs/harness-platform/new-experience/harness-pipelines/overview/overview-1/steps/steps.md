---
title: "steps"
path: /harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/steps.md
depth: 6
in_degree: 8
out_degree: 6
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- The step categories in the library: CI, Kubernetes, cloud, IaCM, and integration steps
- How steps work inside a stage

## CI stepsDirect link to heading(ci-steps)

Continuous Integration steps handle building, testing, scanning, caching, and publishing artifacts. These steps run in any stage and support both Harness Cloud and self-hosted build infrastructure.

See CI Steps for the full reference.

Step Name

Description

Build & Push to Docker

Build a Docker image and push to Docker registry

Build & Push to ECR

Build and push to AWS ECR

Build & Push to GAR

Build and push to Google Artifact Registry

Build & Push to Harness AR

Build and push to Harness Artifact Registry

Build Intelligence

Auto-cache build outputs for faster builds

Git Clone

Clone repository code

Run \(v2\)

Execute shell scripts

Bandit Security Scan

Python security vulnerability scanning

Gitleaks Security Scan

Secret detection scanning

SBOM Orchestration

Generate/ingest Software Bill of Materials

Save/Restore Cache \(S3\)

Cache to/from AWS S3

Save/Restore Cache \(GCS\)

Cache to/from Google Cloud Storage

Save/Restore Cache \(Harness\)

Cache to/from Harness storage

Upload Artifacts to S3

Upload build artifacts to S3

Upload Artifacts to GCS

Upload build artifacts to GCS

Upload to JFrog Artifactory

Upload Docker images to JFrog
* * *

## Kubernetes stepsDirect link to heading(kubernetes-steps)

Kubernetes steps handle deploying, rolling back, and managing applications on Kubernetes clusters across multiple deployment strategies.

See Kubernetes Steps for the full reference.

K8s Rolling Deploy

Rolling deployment with steady state check

K8s Rolling Rollback

Rollback a rolling release

K8s Blue-Green Deploy

Create services and pods for blue-green

K8s Blue-Green Swap

Swap service selectors between stages

K8s Blue-Green Scale Down

Scale down stage environment

K8s Canary Deploy

Deploy canary subset of pods

K8s Canary Delete

Clean up canary deployment

K8s Apply

Apply manifests to cluster

K8s Delete

Delete resources from cluster

K8s Scale

Scale workloads up/down

K8s Patch

Patch workload resources

K8s Diff

Compare cluster state with manifests

K8s Dry Run

Validate manifests without applying

K8s Steady State Check

Check workload status

K8s Traffic Routing

Shift traffic between versions

Helm Deploy Basic

Deploy chart with basic strategy

Helm Blue-Green Deploy

Blue-green Helm deployment

Helm Canary Deploy

Canary Helm deployment

Helm Rollback

Roll back a Helm release

Helm Delete

Uninstall a Helm release
* * *

## Cloud stepsDirect link to heading(cloud-steps)

Cloud steps handle deploying and managing applications on cloud-native services including ECS, Google Cloud Run, Azure Functions, AWS CDK, SAM, and Serverless Framework.

See Cloud Steps for the full reference.

ECS Blue-Green Deploy

ECS blue-green with target group swap or traffic shift

ECS Run Task

Execute an ECS task

Google Cloud Run Deploy

Deploy to Google Cloud Run

Google Cloud Run Rollback

Rollback a Cloud Run revision

Google Cloud Run Traffic Shift

Shift traffic between Cloud Run revisions

Google Cloud Run Job

Execute a Cloud Run job

Azure Function Deploy

Deploy Azure Functions

Azure Function Rollback

Rollback Azure Functions deployment

AWS CDK Deploy

Deploy infrastructure with AWS CDK

AWS CDK Destroy

Tear down AWS CDK stacks

AWS SAM Build

Build Serverless Application Model artifacts

AWS SAM Deploy

Deploy Serverless Application Model stacks

Serverless Deploy

Deploy with Serverless Framework

Serverless Package

Package Serverless Framework application

Serverless Rollback

Rollback Serverless Framework deployment

SSH

Execute shell on remote host

WinRM

Execute PowerShell on remote host

Email

Send email notifications
* * *

## IaCM stepsDirect link to heading(iacm-steps)

Infrastructure as Code Management steps handle provisioning and managing infrastructure using Terraform, OpenTofu, and related tooling. These steps provide first-class support for infrastructure lifecycle operations within pipelines.

See IaCM Steps for the full reference.

Terraform Step

Run Terraform commands \(init, plan, apply, destroy, etc.\)

OpenTofu Step

Run OpenTofu commands

TFLint Step

Run TFLint for Terraform linting

Tofu Module Test

Test OpenTofu modules
* * *

## Integration stepsDirect link to heading(integration-steps)

Integration steps connect pipelines with external services for HTTP requests, ticketing systems, approvals, and CI/CD tool orchestration.

See Integration Steps for the full reference.

HTTP Step

Execute HTTP requests with assertions and output variables

Jira Create

Create Jira issues

Jira Update

Update Jira issues

Jira Approval

Approve/reject via Jira

ServiceNow Create

Create ServiceNow tickets

ServiceNow Update

Update ServiceNow tickets

ServiceNow Approval

Approve/reject via ServiceNow

ServiceNow Import Set

Import records

Jenkins Build

Execute Jenkins jobs

Bamboo Build

Execute Bamboo plans

AI Verify

AI-based verification with intelligent anomaly detection and log analysis
* * *

## How steps workDirect link to heading(how-steps-work)

Every step in the Harness New Experience step library follows a consistent template-based architecture. Understanding the anatomy of a step helps you use steps effectively and troubleshoot issues when they arise.
- **Versioned Templates**: Each step is a versioned template \(semver\) stored in the template library. You reference steps by name and version \(e.g., `buildAndPushToDocker@1.0.0`\).
- **Typed Inputs**: Steps declare typed inputs \(`string`, `boolean`, `select`, `connector`, `array`, `key-value-pairs`, `list`\) that are validated before execution.
- **Layout Configuration**: Steps have a layout configuration that controls how the UI renders input fields in the visual pipeline editor.
- **Containerized Execution**: Steps execute in containers \(Docker images like `plugins/kaniko`, `harnessdev/helm-deploy:0.0.1`, etc.\).
- **Strategies**: Steps can be composed into strategies \(groups of steps for deploy workflows such as rolling, canary, or blue-green\).
- **Conditional Execution**: Steps support conditional execution via `if` expressions, enabling dynamic pipeline behavior based on runtime context.

### Using a step in a pipelineDirect link to heading(using-a-step-in-a-pipeline)

Reference a step by its template name and version using the `uses` keyword, and pass inputs via the `with` block.

### Step template anatomyDirect link to heading(step-template-anatomy)

Behind every step in the library is a template definition that declares the step's identity, inputs, layout, and container execution configuration. See Step Templates for a full reference.

**Step versioning**

Each step in the library is independently versioned using semver. Pin specific versions in your pipelines for stability, or use `@latest` for the newest version.

## Next stepsDirect link to heading(next-steps)
- Go to [CI steps reference](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/ci.md) to build, test, and publish artifacts.
- Go to [Kubernetes and Helm steps](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/kubernetes.md) to deploy to Kubernetes.
- Go to [Cloud deployment steps](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/cloud.md) to deploy to cloud services.
- Go to [Infrastructure as Code steps](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/iacm.md) to run infrastructure as code.
- Go to [Integration steps reference](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/integrations.md) to connect to external systems.

| [Previous Step YAML reference](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps.md) | [Next CI steps reference](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/ci.md) |

Last updated 5 days ago

Was this helpful?
step-usage.yaml

```
pipeline:
 stages:
  - name: build
   steps:
    - name: build-docker-image
     uses: buildAndPushToDocker@1.0.0
     with:
      connector: account.dockerhub
      repo: myorg/myapp
      tags:
       - latest
       - ${{ pipeline.seq_id }}
```
step-template-anatomy.yaml

```
template:
 id: stepName
 name: Step Display Name
 version: 1
 module:
  - ci
 inputs:
  connector:
   type: connector
   label: Docker Connector
   required: true
  tags:
   type: array
   label: Tags
   required: true
 layout:
  - connector
  - tags
 step:
  run:
   container:
    image: plugins/kaniko
   env:
    PLUGIN_TAGS: ${{inputs.tags}}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness New Experience ships with 109\+ pre-built step templates across the CI, CD, IaCM, CV, and Integration categories. Steps are the building blocks of pipelines: each step is a versioned, containerized action that runs inside a pipeline stage. The step library uses a template-based architecture where each step is defined in YAML with typed inputs, layout configuration, and containerized execution.

**109\+** total steps

**5** categories \(CI, CD, IaCM, CV, Integration\)

**All versioned** \(semver\)

**Containerized** execution