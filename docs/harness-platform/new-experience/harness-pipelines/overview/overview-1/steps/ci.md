---
title: "ci"
path: /harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/ci.md
depth: 6
in_degree: 2
out_degree: 3
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to build and push images to Docker, ECR, GAR, and Harness Artifact Registry
- How to use Build Intelligence, Git clone, and cache steps
- How to upload artifacts, run security scans, and orchestrate SBOMs

## Build and push to DockerDirect link to heading(build-and-push-to-docker)

**Template:** `buildAndPushToDocker@1.0.0` · Module: CI

Build a Docker image from a Dockerfile and push it to a Docker registry. Uses buildx \(with caching enabled\) or kaniko \(without caching\). Supported on Linux only.

Input

Type

Required

Description

`connector`

connector \(Docker\)

Yes

Select the Harness Docker connector

`repo`

string

Docker repository \(format: `hub-user/repo-name`\)

`tags`

array

One or more tags for the Docker image

`caching`

boolean

Yes \(default: `true`\)

Enable Docker layer caching

`dockerfile`

No

Dockerfile name \(default: root folder Dockerfile\)

`context`

Build context directory

`target`

Docker target build stage

`buildargs`

key-value-pairs

Docker build-time variables \(`--build-arg`\)

`labels`

Metadata labels for the image

`cacherepo`

Remote cache repository name

`baseimageconnector`

Authenticated connector for base images

`envvars`

Environment variables

**Caching behavior**

When caching is enabled, the step uses buildx with layer caching for faster builds. When disabled, it falls back to kaniko.
* * *

## Build and push to ECRDirect link to heading(build-and-push-to-ecr)

**Template:** `buildAndPushToECR@1.0.0` · Module: CI

Build a Docker image and push to AWS Elastic Container Registry. Supported on Linux only.

connector \(AWS\)

AWS connector

ECR repository name

Image tags

`region`

AWS region

`account_id`

AWS account ID

Enable layer caching

Dockerfile name
* * *

## Build and push to GARDirect link to heading(build-and-push-to-gar)

**Template:** `buildAndPushToGAR@1.0.0` · Module: CI

Build a Docker image and push to Google Artifact Registry. Supported on Linux only.

connector \(GCP\)

GCP connector

GAR repository \(format: `region-docker.pkg.dev/project/repo`\)

`project`

GCP project ID
* * *

## Build and push to Harness Artifact RegistryDirect link to heading(build-and-push-to-harness-artifact-registry)

**Template:** `buildAndPushToHarness@1.0.0` · Module: CI

Build a Docker image and push to Harness Artifact Registry. Supports Linux only.

Harness Docker connector

Harness artifact repository
* * *

## Build IntelligenceDirect link to heading(build-intelligence)

**Template:** `BuildIntelligence@1.0.2` · Module: CI

Automatically caches build outputs to improve build times. Supported on Cloud and Kubernetes build infrastructure. Runs as a background step that sets up the Harness cache server alongside your build.
- Runs as a background step
- Sets up a cache server container \(`harness/harness-cache-server`\)
- Supports Gradle plugin integration \(v0.0.4\)
- Works on Cloud and Kubernetes infrastructure

**Background service**

Build Intelligence runs as a background service. Add it at the beginning of your stage before other build steps to enable automatic caching.
* * *

## Git cloneDirect link to heading(git-clone)

**Template:** `gitCloneStep@1.0.0` · Module: CI

Clone repository code for use in subsequent pipeline steps.

connector \(Git\)

Git connector

Repository URL

`branch`

Branch to clone

`depth`

integer

Clone depth \(shallow clone\)

`path`

Target directory
* * *

## Run step \(v2\)Direct link to heading(run-step-v2)

**Template:** `run_v2@1.0.1` · Module: CI

Generic script execution step for running commands in your pipeline. Supports multiple shells and containerized execution. This is the enhanced version of the built-in run step with additional containerization support.
* * *

## Cache management stepsDirect link to heading(cache-management-steps)

Six steps for saving and restoring caches across pipeline runs, supporting AWS S3, Google Cloud Storage, and Harness-managed storage.

Step

Template ID

Version

Save Cache to S3

1.0.0

Preserve files in AWS S3

Restore Cache from S3

Restore files from AWS S3

Save Cache to GCS

Preserve files in Google Cloud Storage

Restore Cache from GCS

Restore files from Google Cloud Storage

Save Cache to Harness

1.0.2

Save cache to Harness storage

Restore Cache from Harness

Restore cache from Harness storage
* * *

## Artifact upload stepsDirect link to heading(artifact-upload-steps)

Three steps for uploading build artifacts to external storage providers.

Upload to S3

`uploadArtifactsToS3`

Upload artifacts to AWS S3

Upload to GCS

`uploadArtifactsToGCS`

Upload artifacts to Google Cloud Storage

Upload to JFrog

`uploadArtifactsToJfrogArtifactory`

Upload Docker images to JFrog Artifactory
* * *

## Security scanning stepsDirect link to heading(security-scanning-steps)

Integrate security scanning directly into your CI pipelines to detect vulnerabilities and hardcoded secrets early in the development lifecycle.

### Bandit security scanDirect link to heading(bandit-security-scan)

**Template:** `banditStep@1.0.0`

Performs Python security vulnerability scanning using Bandit static analysis. Supports orchestrated scan and manual upload modes. Target types include repository scanning with auto or manual target and variant detection.

### Gitleaks security scanDirect link to heading(gitleaks-security-scan)

**Template:** `gitleaksStep@1.0.0`

Performs secret detection scanning using Gitleaks. Identifies hardcoded secrets, API keys, and passwords in your codebase. Supports orchestrated scan and manual upload modes.
* * *

## SBOM orchestrationDirect link to heading(sbom-orchestration)

**Template:** `sbomOrchestrationStep@1.0.0` · Module: CI

Generates or ingests Software Bill of Materials \(SBOM\) with optional attestation and drift detection.

`mode`

choice

`generation` or `ingestion`

`tool`

`Syft` or `cdxgen` \(visible in generation mode\)

`format`

`spdx-json` or `cyclonedx-json`

`source`

`artifact-registry`, `third-party`, `repository`, or `harness`

## Next stepsDirect link to heading(next-steps)
- Go to [Step library](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/steps.md) to browse the other step categories.
- Go to [Step YAML reference](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps.md) to review the common step properties.

| [Previous Step library](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/steps.md) | [Next Kubernetes and Helm steps](../../../../../../harness-platform/new-experience/harness-pipelines/overview/overview-1/steps/kubernetes.md) |

Last updated 5 days ago

Was this helpful?
example.yaml

```
steps:
 - name: Build and Push
  uses: buildAndPushToDocker@1.0.0
  with:
   connector: account.dockerhub
   repo: myorg/myapp
   tags:
    - latest
    - ${{ pipeline.seq_id }}
   caching: true
   dockerfile: Dockerfile
   context: .
   buildargs:
    NODE_ENV: production
```
```
steps:
 - name: Push to ECR
  uses: buildAndPushToECR@1.0.0
  with:
   connector: account.aws_prod
   repo: myapp
   region: us-east-1
   account_id: "123456789012"
   tags:
    - ${{ pipeline.seq_id }}
```
```
steps:
 - name: Push to GAR
  uses: buildAndPushToGAR@1.0.0
  with:
   connector: account.gcp
   repo: us-docker.pkg.dev/my-project/my-repo/myapp
   project: my-project
   tags:
    - latest
```
```
steps:
 - name: Push to Harness AR
  uses: buildAndPushToHarness@1.0.0
  with:
   connector: account.harness_docker
   repo: myorg/myapp
   tags:
    - ${{ pipeline.seq_id }}
```
```
steps:
 - name: Build Intelligence
  uses: BuildIntelligence@1.0.2
```
```
steps:
 - name: Clone Repo
  uses: gitCloneStep@1.0.0
  with:
   connector: account.github
   repo: https://github.com/myorg/myapp
   branch: main
   depth: 1
```
```
steps:
 - name: Run Tests
  uses: run_v2@1.0.1
  with:
   script: |
    npm install
    npm test
```
```
steps:
 - name: Restore Cache
  uses: RestoreCacheFromHarness@1.0.2
  with:
   key: node-modules-{{ checksum "package-lock.json" }}
   paths:
    - node_modules
 - run: npm test
 - name: Save Cache
  uses: SaveCacheToHarness@1.0.2
  with:
   key: node-modules-{{ checksum "package-lock.json" }}
   paths:
    - node_modules
```
```
steps:
 - name: Upload to S3
  uses: uploadArtifactsToS3@1.0.0
  with:
   connector: account.aws
   bucket: my-build-artifacts
   source: ./dist/**
   target: builds/${{ pipeline.seq_id }}/
```
```
steps:
 - name: Python Security Scan
  uses: banditStep@1.0.0
  with:
   mode: orchestratedScan
   type: repository
   detection: auto
 - name: Secret Detection
  uses: gitleaksStep@1.0.0
  with:
   mode: orchestratedScan
   type: repository
   detection: auto
```
```
steps:
 - name: Generate SBOM
  uses: sbomOrchestrationStep@1.0.0
  with:
   mode: generation
   tool: Syft
   format: spdx-json
   source: artifact-registry
   image: myorg/myapp:latest
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness CI steps provide purpose-built actions for building, testing, scanning, and publishing artifacts within your pipelines. Each step is a versioned template referenced using the `uses:` keyword with a set of typed inputs.