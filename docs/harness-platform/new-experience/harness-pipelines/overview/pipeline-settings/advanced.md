---
title: "Pipeline-level: disable clone for all stages"
path: /harness-platform/new-experience/harness-pipelines/overview/pipeline-settings/advanced.md
depth: 5
in_degree: 3
out_degree: 5
images_b64: 0
---
# Pipeline-level: disable clone for all stages
pipeline:
clone: false
stages:
  - name: notify
steps:
    - run: curl -X POST https://api.example.com/notify
```
clone-custom.yaml

```
pipeline:
clone:
depth: 1
submodules: recursive
lfs: true
tags: true
stages:
  - name: build
steps:
    - run: make build
```
clone-stage-override.yaml

```
stages:
 - name: build
steps:
   - run: npm run build
 - name: deploy
clone: false
steps:
   - run: |
# No source code needed for deployment
kubectl apply -f https://raw.githubusercontent.com/org/repo/main/k8s/deploy.yaml
```
permissions-schema.ts

```
interface Permissions {
// Repository permissions
contents: "read" | "write"

// Pull request permissions
pull_requests: "read" | "write"

// Issue permissions
issues: "read" | "write"

// Package permissions
packages: "read" | "write"

// Deployment permissions
deployments: "read" | "write"

// ID token permissions (for OIDC)
id_token: "write"
}
```
permissions-example.yaml

```
pipeline:
permissions:
contents: read
packages: write
id_token: write
stages:
  - name: build-and-publish
steps:
    - run: npm ci
    - run: npm run build
    - run: npm publish
```
report-schema.ts

```
interface ReportConfig {
// Report format
type: "junit" | "nunit"

// Glob patterns for report files
paths: string[]

// Whether to fail the step if reports are not found
fail_on_missing: boolean
}
```
reports-junit.yaml

```
steps:
 - name: unit-tests
run: npm test -- --ci --reporters=default --reporters=jest-junit
reports:
type: junit
paths:
    - "junit.xml"

 - name: integration-tests
run: pytest tests/ --junitxml=report.xml
reports:
type: junit
paths:
    - "report.xml"
```
reports-nunit.yaml

```
steps:
 - name: dotnet-tests
run: dotnet test --logger "trx" --logger "nunit"
reports:
type: nunit
paths:
    - "**/*.xml"
fail_on_missing: true
```
reports-wildcard.yaml

```
steps:
 - name: test-all
run: make test
reports:
type: junit
paths:
    - "**/target/surefire-reports/*.xml"
    - "**/build/test-results/**/*.xml"
    - "**/coverage/junit-*.xml"
```
complete-pipeline.yaml

```
pipeline:
# Typed inputs
inputs:
version:
type: string
description: "Release version"
required: true
validation:
regex: "^\d+.\d+.\d+$"
message: "Must be semver format"
environment:
type: choice
options: [staging, production]
default: staging
dry_run:
type: boolean
default: false

# Event triggers
on:
push:
branches:
include:
     - main
     - "release/*"
pull_request:
branches:
include:
     - main

# Concurrency control
concurrency:
group: deploy-${{ inputs.environment }}
cancel_in_progress: false

# Global environment variables
env:
REGISTRY: docker.io
IMAGE_NAME: my-org/my-app

# Pipeline permissions
permissions:
contents: read
packages: write

stages:
# ---- Build Stage ----
  - name: build
runtime:
type: cloud
spec:
size: large
cache:
key: node-${{ hashFiles('**/package-lock.json') }}
restore_keys:
     - node-
paths:
     - node_modules/
steps:
    - run: npm ci
    - run: npm run build
    - name: compute-tag
run: |
TAG="${{ inputs.version }}-$(git rev-parse --short HEAD)"
echo "IMAGE_TAG=$TAG" >> $HARNESS_OUTPUT

# ---- Test Stage (Matrix) ----
  - name: test
strategy:
matrix:
node: ["18", "20", "22"]
fail_fast: true
cache:
key: node-${{ hashFiles('**/package-lock.json') }}
paths:
     - node_modules/
steps:
    - run: npm ci
    - name: run-tests
run:
script: npm test -- --ci
reports:
type: junit
paths:
       - "junit.xml"

# ---- Security Scan ----
  - name: security-scan
steps:
    - name: scan
action:
uses: security-scanner
with:
severity_threshold: high
fail_on_critical: true

# ---- Build & Push Image ----
  - name: build-image
steps:
    - name: docker-build
action:
uses: docker-build-push
with:
registry: ${{ env.REGISTRY }}
repo: ${{ env.IMAGE_NAME }}
tags:
        - ${{ stages.build.output.IMAGE_TAG }}
        - latest
dockerfile: Dockerfile
context: .
username: ${{ secrets.DOCKER_USER }}
password: ${{ secrets.DOCKER_PASS }}

# ---- Deploy to Staging ----
  - name: deploy-staging
if: ${{ inputs.environment }} == "staging" || ${{ inputs.environment }} == "production"
service: my-app
environment:
name: staging
deploy-to: non-production
on_failure:
action: retry
retry:
count: 2
interval: 30s
steps:
    - run: |
if [ "${{ inputs.dry_run }}" = "true" ]; then
echo "DRY RUN: Would deploy ${{ stages.build.output.IMAGE_TAG }}"
else
kubectl set image deployment/my-app \

app=${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:${{ stages.build.output.IMAGE_TAG }}
kubectl rollout status deployment/my-app --timeout=5m
fi

# ---- Staging Verification ----
  - name: verify-staging
if: ${{ inputs.dry_run }} != true
steps:
    - run: ./smoke-test.sh staging
    - run: ./integration-test.sh staging

# ---- Production Approval ----
  - name: production-approval
if: ${{ inputs.environment }} == "production"
approval:
uses: harness
with:
approvers:
groups:
       - release-managers
minimum: 2
message: |
Approve deployment of ${{ inputs.version }} to production.
Image: ${{ stages.build.output.IMAGE_TAG }}
Staging verification: passed
timeout: 8h

# ---- Deploy to Production ----
  - name: deploy-production
if: ${{ inputs.environment }} == "production"
service: my-app
environment:
name: production
deploy-to: production
on_failure:
    - action: retry
retry:
count: 1
interval: 15s
    - action: rollback
rollback:
steps:
       - run: kubectl rollout undo deployment/my-app
steps:
    - run: |
kubectl set image deployment/my-app \

app=${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:${{ stages.build.output.IMAGE_TAG }}
kubectl rollout status deployment/my-app --timeout=10m

# ---- Notify ----
  - name: notify
if: always()
steps:
    - action:
uses: slack
with:
channel: "#deployments"
webhook_url: ${{ secrets.SLACK_WEBHOOK }}
message: |
Pipeline ${{ pipeline.status }} for ${{ inputs.version }}
Environment: ${{ inputs.environment }}
Image: ${{ stages.build.output.IMAGE_TAG }}
Triggered by: ${{ trigger.user }}
```
---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This section covers advanced pipeline capabilities including caching, volumes, concurrency control, container configuration, clone settings, permissions, and test reporting. Go to [Execution controls](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls.md) for failure strategies, looping strategies, conditional execution, and timeouts.
* * *

## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to configure caching and volumes
- How to control concurrency and container configuration
- How to configure repository cloning and permissions
- How to publish test reports
- A complete pipeline example that combines these capabilities

## CachingDirect link to heading(caching)

Caching preserves files between pipeline runs to speed up builds. Harness New Experience supports key-based caching with automatic invalidation based on file hashes.

cache-schema.ts

```
interface CacheConfig {
// Cache key (supports expressions and hashFiles)
key: string

// Fallback keys to try if the primary key misses
restore_keys: string[]

// Paths to cache
paths: string[]

// Cache backend (auto, s3, gcs)
backend: string
}
```
### Node.js cacheDirect link to heading(nodejs-cache)

### Multi-language cacheDirect link to heading(multi-language-cache)

**Cache invalidation**

Cache keys are matched exactly. When the hash of your lock files changes, the primary key will miss and Harness will try the `restore_keys` in order. After the stage completes, the cache is saved under the primary key.
* * *

## VolumesDirect link to heading(volumes)

Volumes provide shared storage between steps within a stage. They are useful for sharing build artifacts, caches, or data between steps that run in different containers.

### Temporary volumeDirect link to heading(temporary-volume)

### Host volumeDirect link to heading(host-volume)

### Persistent volume claimDirect link to heading(persistent-volume-claim)
* * *

## Concurrency controlDirect link to heading(concurrency-control)

Concurrency control limits how many instances of a pipeline or stage can run simultaneously. This prevents resource contention and ensures orderly deployments.

### Pipeline-level concurrencyDirect link to heading(pipeline-level-concurrency)

### Stage-level concurrencyDirect link to heading(stage-level-concurrency)
* * *

## Container configurationDirect link to heading(container-configuration)

Steps can run inside specific container images with custom configuration for pull policies, credentials, resource limits, and entry points.

### Full container configurationDirect link to heading(full-container-configuration)

### Privileged container \(Docker-in-Docker\)Direct link to heading(privileged-container-docker-in-docker)
* * *

## Clone configurationDirect link to heading(clone-configuration)

Configure how and whether the pipeline repository is cloned at the pipeline or stage level.

### Disable cloneDirect link to heading(disable-clone)

### Custom clone configurationDirect link to heading(custom-clone-configuration)

### Stage-level clone overrideDirect link to heading(stage-level-clone-override)
* * *

## PermissionsDirect link to heading(permissions)

Pipeline permissions control access to resources and operations. Permissions can be configured at the pipeline, stage, or step level.

**Least privilege**

Always apply the principle of least privilege. Grant only the permissions that are strictly required for the pipeline to function. Avoid granting `write` permissions unless the pipeline actually needs to modify resources.
* * *

## Test reportsDirect link to heading(test-reports)

Test reports collect and display test results in the Harness UI. Harness New Experience supports JUnit and NUnit report formats with automatic parsing, trend analysis, and flaky test detection.

### JUnit reportsDirect link to heading(junit-reports)

### NUnit reportsDirect link to heading(nunit-reports)

### Wildcard report pathsDirect link to heading(wildcard-report-paths)

**Report aggregation**

When multiple report files match the glob patterns, Harness automatically aggregates all results into a single test summary. This works across parallel test splits and matrix instances.
* * *

## Complete pipeline exampleDirect link to heading(complete-pipeline-example)

The following example demonstrates many advanced features combined in a single production-grade pipeline: typed inputs, caching, matrix testing, container steps, concurrency control, failure strategies, approvals, and multi-environment deployment.

**Pipeline design**

This example follows best practices for production pipelines: typed inputs with validation, dependency caching, parallel testing, security scanning, progressive deployment with staging verification, approval gates, automated rollback, and notifications regardless of outcome.

## Next stepsDirect link to heading(next-steps)
- Go to [Execution controls](../../../../../harness-platform/new-experience/harness-pipelines/overview/execution-controls.md) to configure failure strategies, looping strategies, conditional execution, and timeouts.
- Go to [Infrastructure and runtimes](../../../../../harness-platform/new-experience/harness-pipelines/overview/overview/infrastructure.md) to configure the runtime.
- Go to [Pipeline YAML reference](../../../../../harness-platform/new-experience/harness-pipelines/overview/yaml-reference.md) to review the pipeline schema.

| [Previous Pipeline settings](../../../../../harness-platform/new-experience/harness-pipelines/overview/pipeline-settings.md) | [Next Input sets](../../../../../harness-platform/new-experience/harness-pipelines/overview/input-sets.md) |

Last updated 5 days ago

Was this helpful?
cache-node.yaml

```
stages:
 - name: build
cache:
key: node-${{ hashFiles('**/package-lock.json') }}
restore_keys:
    - node-
paths:
    - node_modules/
    - ~/.npm
steps:
   - run: npm ci
   - run: npm run build
   - run: npm test
```
cache-multi.yaml

```
stages:
 - name: build
cache:
key: deps-${{ hashFiles('**/go.sum', '**/package-lock.json') }}
restore_keys:
    - deps-go-${{ hashFiles('**/go.sum') }}
    - deps-node-${{ hashFiles('**/package-lock.json') }}
    - deps-
paths:
    - node_modules/
    - ~/go/pkg/mod
    - ~/.cache/go-build
steps:
   - run: go mod download
   - run: npm ci
   - run: make build
```
volume-schema.ts

```
interface VolumeConfig {
// Volume name
name: string

// Volume type
type: "temp" | "host" | "claim"

// Mount path inside the container
path: string

// Persistent volume claim name (for claim type)
claim_name: string

// Host path (for host type)
host_path: string

// Size limit (for temp type)
size: string
}
```
volume-temp.yaml

```
stages:
 - name: build-and-test
volumes:
   - name: build-output
type: temp
path: /workspace/dist
size: 5Gi
steps:
   - name: build
run: npm run build --output /workspace/dist
container: node:20
   - name: test
run: npm test -- --coverage-dir /workspace/dist/coverage
container: node:20
```
volume-host.yaml

```
stages:
 - name: build
runtime:
type: shell
volumes:
   - name: docker-socket
type: host
host_path: /var/run/docker.sock
path: /var/run/docker.sock
steps:
   - run: docker build -t my-app .
```
volume-pvc.yaml

```
stages:
 - name: build
runtime:
type: kubernetes
spec:
connector: k8s-cluster
namespace: ci
volumes:
   - name: shared-cache
type: claim
claim_name: ci-cache-pvc
path: /cache
steps:
   - run: |
cp -r /cache/node_modules node_modules/ 2>/dev/null || true
npm ci
cp -r node_modules/ /cache/node_modules/
```
concurrency-schema.ts

```
interface ConcurrencyConfig {
// Group name for concurrency grouping
group: string

// Whether to cancel in-progress runs
cancel_in_progress: boolean

// Maximum number of concurrent runs (default: 1)
limit: number
}
```
concurrency-pipeline.yaml

```
pipeline:
concurrency:
group: deploy-${{ trigger.branch }}
cancel_in_progress: false
limit: 1
stages:
  - name: deploy
steps:
    - run: ./deploy.sh
```
concurrency-stage.yaml

```
stages:
 - name: deploy-staging
concurrency:
group: staging-deploy
cancel_in_progress: true
steps:
   - run: ./deploy.sh staging
 - name: deploy-production
concurrency:
group: production-deploy
cancel_in_progress: false
steps:
   - run: ./deploy.sh production
```
container-schema.ts

```
interface ContainerConfig {
// Container image
image: string

// Image pull policy
pull: "always" | "never" | "if-not-present"

// Registry credentials
credentials: {
username: string
password: string
}

// Entry point override
entrypoint: string | string[]

// Resource limits
resources: {
requests: { cpu: string; memory: string }
limits: { cpu: string; memory: string }
}

// Privileged mode
privileged: boolean

// User to run as
user: string

// Additional volumes
volumes: VolumeMount[]

// Network mode
network: string
}
```
container-full.yaml

```
steps:
 - name: build
run: go build -o /output/app ./cmd/...
container:
image: golang:1.23-alpine
pull: if-not-present
credentials:
username: ${{ secrets.REGISTRY_USER }}
password: ${{ secrets.REGISTRY_PASS }}
resources:
requests:
cpu: "1"
memory: 2Gi
limits:
cpu: "2"
memory: 4Gi
user: "1000"
env:
GOPROXY: https://proxy.golang.org
CGO_ENABLED: "0"
```
container-dind.yaml

```
steps:
 - name: build-image
run: |
docker build -t my-app:latest .
docker push my-app:latest
container:
image: docker:24-dind
privileged: true
env:
DOCKER_TLS_CERTDIR: ""
```
clone-config-schema.ts

```
interface CloneConfig {
// Clone depth (0 = full, 1 = shallow)
depth: number
// Initialize submodules
submodules: boolean | "recursive"
// Disable LFS
lfs: boolean
// Fetch tags
tags: boolean
// Specific ref to checkout
ref: string
// Alternative repository
repo: string
// Connector for authentication
connector: string
}
```
clone-disable.yaml

```