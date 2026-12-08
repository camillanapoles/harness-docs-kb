---
title: "Format: base64(username:password) or base64(username:token)"
path: /continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/docker-buildx-bake.md
depth: 5
in_degree: 2
out_degree: 7
images_b64: 0
---
# Format: base64(username:password) or base64(username:token)
ECR_AUTH=$(echo -n "AWS:${ECR_TOKEN}" | base64 -w 0)
GHCR_AUTH=$(echo -n "${GITHUB_USERNAME}:${GITHUB_TOKEN}" | base64 -w 0)

# Final JSON structure
{
"auths": {
"ghcr.io": {
"auth": "base64_encoded_credentials"
},
"123456789012.dkr.ecr.us-east-1.amazonaws.com": {
"auth": "base64_encoded_credentials"
}
}
}
```
```
bake_options: "-f;<+matrix.version>.hcl;image"
```
```
envVariables:
ECR_SLUG: "123456789012.dkr.ecr.us-east-1.amazonaws.com/myapp"
GHCR_SLUG: "ghcr.io/myorg/myapp"
TAG: "0.0.1"
ARCH: "amd64"
```
```bash
docker buildx imagetools create \

-t "registry/app:tag" \

"registry/app:tag-amd64" \

"registry/app:tag-arm64"
```
group "default" {
 targets = ["backend", "frontend"]
}

target "backend" {
 context  = "./backend"
 dockerfile = "Dockerfile"
 platforms = ["linux/amd64", "linux/arm64"]
 tags = [
  "${REGISTRY}/backend:${TAG}",
  "${REGISTRY}/backend:latest"
 ]
 cache-from = ["type=registry,ref=${REGISTRY}/backend:cache"]
 cache-to  = ["type=registry,ref=${REGISTRY}/backend:cache,mode=max"]
}

target "frontend" {
 context  = "./frontend"
 dockerfile = "Dockerfile"
 platforms = ["linux/amd64", "linux/arm64"]
 tags = [
  "${REGISTRY}/frontend:${TAG}",
  "${REGISTRY}/frontend:latest"
 ]
 cache-from = ["type=registry,ref=${REGISTRY}/frontend:cache"]
 cache-to  = ["type=registry,ref=${REGISTRY}/frontend:cache,mode=max"]
}
```
```
{
 "variable": {
  "TAG": {
   "default": "latest"
  },
  "REGISTRY": {
   "default": "docker.io/myorg"
  }
 },
 "target": {
  "app": {
   "context": ".",
   "dockerfile": "Dockerfile",
   "platforms": ["linux/amd64", "linux/arm64"],
   "tags": [
    "${REGISTRY}/myapp:${TAG}",
    "${REGISTRY}/myapp:latest"
   ],
   "cache-from": ["type=registry,ref=${REGISTRY}/myapp:cache"],
   "cache-to": ["type=registry,ref=${REGISTRY}/myapp:cache,mode=max"]
  }
 }
}
```
```
version: "3.8"

services:
 app:
  build:
   context: .
   dockerfile: Dockerfile
   platforms:
    - linux/amd64
    - linux/arm64
   cache_from:
    - type=registry,ref=docker.io/myorg/myapp:cache
   cache_to:
    - type=registry,ref=docker.io/myorg/myapp:cache,mode=max
  image: docker.io/myorg/myapp:latest
```
```
variable "VERSION" {
 default = "latest"
}

target "app" {
 context = "."
 platforms = ["linux/amd64", "linux/arm64"]
}
```
```
target "app" {
 tags = ["prod.registry.com/app:${VERSION}"]
 cache-to = ["type=registry,ref=prod.registry.com/app:cache"]
}
```
```
target "app" {
 tags = ["staging.registry.com/app:${VERSION}"]
 cache-to = ["type=registry,ref=staging.registry.com/app:cache"]
}
```
```
settings:
 bake_file: docker-bake.hcl
 bake_options: "-f;prod.hcl;app" # Loads both docker-bake.hcl and prod.hcl
```
```
variable "GIT_COMMIT" {
 default = "dev"
}

variable "GIT_BRANCH" {
 default = "main"
}

variable "BUILD_NUMBER" {
 default = "0"
}

target "app" {
 tags = [
  "docker.io/myorg/myapp:${GIT_COMMIT}",
  "docker.io/myorg/myapp:${GIT_BRANCH}-${BUILD_NUMBER}",
  "docker.io/myorg/myapp:latest"
 ]
}
```
```
spec:
 settings:
  bake_file: docker-bake.hcl
 envVariables:
  GIT_COMMIT: <+codebase.commitSha>
  GIT_BRANCH: <+codebase.branch>
  BUILD_NUMBER: <+pipeline.sequenceId>
```
```bash
# syntax=docker/dockerfile:1 <a href="#syntaxdockerdockerfile1" id="syntaxdockerdockerfile1"></a>
FROM python:3.12

# Mount secret at build time <a href="#mount-secret-at-build-time" id="mount-secret-at-build-time"></a>
RUN --mount=type=secret,id=pip_token \

  pip config set global.extra-index-url \

  https://token:$(cat /run/secrets/pip_token)@private.pypi.org/simple

RUN pip install my-private-package
```
```
target "app" {
 secret = ["id=pip_token,env=PIP_TOKEN"]
 tags = ["docker.io/myorg/app:latest"]
}
```
```
spec:
 settings:
  bake_file: docker-bake.hcl
 envVariables:
  PIP_TOKEN: <+secrets.getValue("pip_token")>
```
```
settings:
 bake_file: docker-bake.hcl
 builder_driver: docker-container
```
```bash
# Check the JSON structure
echo '<+pipeline.stages.Setup.spec.execution.steps.Create_Docker_Config.output.outputVariables.DOCKER_CONFIG_JSON>' | jq .

# Ensure all registries are present
{
 "auths": {
  "docker.io": { "auth": "..." },
  "gcr.io": { "auth": "..." },
  "ghcr.io": { "auth": "..." }
 }
}
```
```bash
# Use tr to remove newlines
export DOCKER_CONFIG_JSON="$(tr -d '\n' < docker-config.json)"
```
```bash
# Correct
ECR_AUTH=$(echo -n "AWS:${ECR_TOKEN}" | base64 -w 0)

# Incorrect (will have newlines)
ECR_AUTH=$(echo -n "AWS:${ECR_TOKEN}" | base64)
```
```
platform:
 os: Linux
 arch: Arm64 # Must match the target platform
```
```
settings:
 bake_file: docker-bake.hcl # In repo root
 # OR
 bake_file: build/docker-bake.hcl # In build directory
```
```
settings:
 bake_options: "-f;<+matrix.version>.hcl;image"
```
```
variable "TAG" {
 default = "latest"
}
```
```
envVariables:
 TAG: <+codebase.commitSha>
```
```
# Check if source images exist
docker buildx imagetools inspect registry/app:tag-amd64
docker buildx imagetools inspect registry/app:tag-arm64
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

[Docker Buildx Bake](https://docs.docker.com/build/bake/) is an advanced build orchestration feature that allows you to define and manage complex build configurations using HCL, JSON, or Docker Compose files. Unlike traditional single-target builds, Bake enables you to build multiple targets simultaneously, push to multiple registries, and manage sophisticated build matrices with declarative configuration.

In Harness CI, you can use Docker Buildx Bake through the **Plugin** step with the `drone-buildx` plugin to orchestrate complex container builds, such as:
- Multi-architecture builds \(AMD64, ARM64, etc.\)
- Multi-registry pushes in a single step
- Build matrices \(multiple versions, variants\)
- Advanced caching strategies
- OIDC-based authentication

**ADVANCED FEATURE**

Docker Buildx Bake is designed for advanced use cases where you need to push to multiple registries or orchestrate complex multi-target builds. For simpler scenarios with a single registry, use the standard [Build and Push steps](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-upload-an-artifact.md).

## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to determine when to use Docker Buildx Bake instead of standard Build and Push steps
- How to configure a Plugin step to use Buildx Bake for multi-registry and multi-platform builds
- How to write Buildx Bake definition files in HCL, JSON, and Docker Compose formats
- How to apply advanced use cases such as OIDC authentication and build matrix strategies

## Before you beginDirect link to heading(before-you-begin)
- **Harness CI pipeline**: You need a [Harness CI pipeline](../../../../../continuous-integration/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md).
- **Dockerfile and codebase**: You need a Dockerfile and codebase to build from.
- **Buildx Bake file**: You need a Buildx Bake definition file in HCL, JSON, or Docker Compose format.
- **Registry credentials**: You need Docker registry credentials stored as Harness secrets or configured via OIDC.

### When to use buildx bakeDirect link to heading(when-to-use-buildx-bake)

Use Docker Buildx Bake when you need:
- **Multi-registry pushes**: Push the same image to multiple registries \(Docker Hub, ECR, GCR, GitHub Container Registry\) in a single build step
- **Multi-architecture builds**: Build and push images for multiple platforms \(linux/amd64, linux/arm64\) in parallel
- **Build matrices**: Build multiple versions or variants of an image \(e.g., different Python versions, different base images\)
- **Complex build orchestration**: Coordinate multiple related builds with dependencies
- **Declarative configuration**: Define all build targets, platforms, tags, and outputs in a single bake file

**PLUGIN STEP ONLY**

Buildx Bake is only available through the **Plugin** step, not the out-of-the-box \(OOTB\) Build and Push steps. OOTB steps support only a single connector, while Bake mode requires passing authentication credentials via the plugin's configuration.

### Bake file basicsDirect link to heading(bake-file-basics)

A Buildx Bake file defines your build targets, platforms, tags, cache configuration, and outputs. Here is a basic example:

### Use buildx bake in a plugin stepDirect link to heading(use-buildx-bake-in-a-plugin-step)

To use Buildx Bake in Harness CI, add a **Plugin** step in your Build stage and configure it to use the `drone-buildx` plugin.

### Basic exampleDirect link to heading(basic-example)

Here is a minimal example that builds and pushes to Docker Hub using Bake:
1. In your Build stage, add a **Plugin** step
2. Configure the following settings:
  - **Name**: `Build and Push with Bake`
  - **Container Registry**: Your Docker connector
  - **Image**: `plugins/buildx`
  - **Settings**:

**SINGLE REGISTRY LIMITATION**

The `username` and `password` settings only work for a single registry. For multi-registry pushes, you must use the `config` setting with a Docker config JSON containing credentials for all registries. See the below.

### Complete example: multi-registry with OIDC and matrix buildsDirect link to heading(complete-example-multi-registry-with-oidc-and-matrix-builds)

This comprehensive example demonstrates building multi-architecture images for multiple Python versions and pushing to both AWS ECR and GitHub Container Registry using OIDC authentication.

### Pipeline overviewDirect link to heading(pipeline-overview)

The pipeline consists of three stages:
1. **Setup Docker Config**: Authenticate with AWS using OIDC and create a Docker config JSON with credentials for multiple registries
2. **Parallel Build Stages**: Build for AMD64 and ARM64 architectures in parallel, with a matrix of Python versions \(3.9-3.12\)
3. **Manifest Stage**: Create multi-architecture manifests combining AMD64 and ARM64 images

### Bake filesDirect link to heading(bake-files)

**Main bake file**:

**Version-specific override files**:

### Complete pipeline YAMLDirect link to heading(complete-pipeline-yaml)

**PLATFORM SELECTION**

The build architecture is determined by the stage's **platform configuration**. Set `platform.arch` to `Amd64` or `Arm64` to control which architecture the build runs on. The `plugins/buildx` image is multi-arch and will automatically run the correct variant for your selected platform.

### Key components explainedDirect link to heading(key-components-explained)

**1. Docker Config JSON format**

The Docker config uses base64-encoded authentication:

The `tr -d '\n'` command removes newlines to create a single-line JSON string, which is required when passing the config as a pipeline variable.

**2. Bake options syntax**

The `bake_options` setting uses semicolon-delimited arguments:

This expands to:
- `-f` flag followed by the version-specific file \(e.g., `3.9.hcl`\)
- `image` as the target name to build

Multiple bake files are merged, with later files overriding earlier ones.

**3. Environment variables in bake files**

Pass variables to bake files via environment variables:

These are automatically available in your bake file as `variable` blocks.

**4. Multi-arch manifest creation**

The manifest stage uses `docker buildx imagetools` to combine platform-specific images:

This creates a single manifest that points to both architecture variants, allowing Docker to automatically pull the correct image for the runtime platform.

### Plugin settingsDirect link to heading(plugin-settings)

### Required settingsDirect link to heading(required-settings)

Setting

Description

Example

Path to your Buildx Bake definition file \(HCL/JSON/Compose\). When set, the plugin runs `docker buildx bake` instead of `docker buildx build`.

`docker-bake.hcl`

### Authentication settingsDirect link to heading(authentication-settings)

You must provide authentication for all registries referenced in your bake file. Choose one of these methods:

`username` and `password`

Registry username and password. **Only works for single registry.**

`username: <+secrets.getValue("dockerhub_username")>`
`password: <+secrets.getValue("dockerhub_password")>`

`config`

Docker config JSON with auth for multiple registries. **Required for multi-registry pushes.**

`config: <+pipeline.stages.Setup.spec.execution.steps.Create_Docker_Config.output.outputVariables.DOCKER_CONFIG_JSON>`

### Optional settingsDirect link to heading(optional-settings)

Default

`bake_options`

Semicolon-delimited extra bake CLI args and/or target names. Do NOT include `--push` or `--load` \(added automatically\).

None

`--progress=plain;web;api`
`-f;override.hcl;image`

`builder_driver`

Buildx builder driver. Use `docker-container` for registry cache exports.

`docker`

`docker-container`

`builder_name`

Custom builder name

Auto-generated

`my-builder`

`metadata_file`

Path to write build metadata

`/tmp/metadata.json`

**IMPORTANT NOTES**
- **Do NOT include** `--push` or `--load` in `bake_options`. The plugin automatically adds `--push` for normal builds and `--load` for dry runs.
- **Driver selection**: If your bake file uses `cache-to` with registry exports, set `builder_driver: docker-container` explicitly. The plugin does not auto-switch the driver in Bake mode.
- **Ignored settings**: In Bake mode, the plugin ignores classic cache environment variables \(`cache_from`, `cache_to`, `no_cache`\). Define cache configuration in your bake file instead.
- **Tar export**: Classic tar export \(`tar_path`\) is not applied in Bake mode. Define outputs in your bake file if needed.

### Bake file examplesDirect link to heading(bake-file-examples)

### HCL format \(recommended\)Direct link to heading(hcl-format-recommended)

### JSON formatDirect link to heading(json-format)

### Docker Compose formatDirect link to heading(docker-compose-format)

### Advanced use casesDirect link to heading(advanced-use-cases)

### Multiple bake files with overridesDirect link to heading(multiple-bake-files-with-overrides)

Use multiple bake files to compose configurations:

**Base configuration**:

**Environment-specific overrides**:

**Pipeline step**:

### Dynamic tagging with Git infoDirect link to heading(dynamic-tagging-with-git-info)

Use Harness expressions for dynamic tags:

**Bake file**:

### Build-time secretsDirect link to heading(build-time-secrets)

Pass secrets to your build without storing them in the final image:

**Dockerfile**:

## TroubleshootingDirect link to heading(troubleshooting)

Build fails with "cache export not supported"

**Problem**: Error message indicates that cache export to registry is not supported.

**Solution**: Set `builder_driver: docker-container` in your plugin settings:

Authentication fails for one of multiple registries

**Problem**: Build succeeds but push fails for one registry in a multi-registry setup.

**Solution**: Verify all registries are in your Docker config JSON with valid credentials:

Docker config JSON formatting error

**Problem**: Error about invalid config JSON or authentication failures.

**Solution**: Ensure the config JSON is a single line without newlines:

Also verify base64 encoding includes the `-w 0` flag to prevent line wrapping:

Platform-specific build fails

**Problem**: Build fails for specific platforms \(e.g., ARM64\).

**Solution**: Verify the stage's platform configuration matches your build requirements:

For ARM builds on AMD64 hosts, QEMU emulation may be needed \(slower but functional\).

Bake file not found

**Problem**: Error indicates the bake file cannot be found.

**Solution**: Ensure the `bake_file` path is relative to your repository root:

Matrix strategy not loading override files

**Problem**: Version-specific override files are not being loaded.

**Solution**: Ensure you use the `-f` flag in `bake_options`:

This tells bake to load both the main file and the version-specific file.

Environment variables not recognized in bake file

**Problem**: Variables defined in the pipeline are not available in the bake file.

**Solution**: Ensure variables are defined in the bake file and passed via `envVariables`:

**Pipeline**:

Manifest creation fails with "manifest not found"

**Problem**: `docker buildx imagetools create` fails with manifest not found.

**Solution**: Verify that the source platform-specific images exist before creating the manifest:

Ensure the Build stages completed successfully before the Manifest stage runs.

## Next stepsDirect link to heading(next-steps)
- Go to [Build and upload artifacts](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-upload-an-artifact.md) to explore all artifact upload options.
- Go to [Build multi-architecture images](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-multi-arch.md) to build images for multiple platforms.
- Go to [AWS OIDC authentication in Harness CI](../../../../../continuous-integration/use-harness-ci/secure-harness-ci/aws-oidc-token-plugin.md) to configure OIDC for registry authentication.

| [Previous Build and Push to GAR](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-gar.md) | [Next Build and Push to GHCR](../../../../../continuous-integration/use-harness-ci/use-harness-ci/build-and-upload-artifacts/build-and-push/build-and-push-to-ghcr.md) |

Last updated 1 month ago

Was this helpful?
variable "REGISTRY" {
default = "docker.io/myorg"
}

group "default" {
targets = ["app"]
}

target "app" {
context = "."
dockerfile = "Dockerfile"
platforms = ["linux/amd64", "linux/arm64"]
tags = [
"${REGISTRY}/myapp:${TAG}",
"${REGISTRY}/myapp:latest"
]
cache-from = ["type=registry,ref=${REGISTRY}/myapp:cache"]
cache-to = ["type=registry,ref=${REGISTRY}/myapp:cache,mode=max"]
}
```
```
bake_file: docker-bake.hcl
username: <+secrets.getValue("dockerhub_username")>
password: <+secrets.getValue("dockerhub_password")>
```
```
- step:
type: Plugin
name: Build and Push with Bake
identifier: build_push_bake
spec:
connectorRef: account.harnessImage
image: plugins/buildx
settings:
bake_file: docker-bake.hcl
username: <+secrets.getValue("dockerhub_username")>
password: <+secrets.getValue("dockerhub_password")>
```
```
variable "PYTHON_VERSION" {
default = "3.12"
}

variable "ARCH" {
default = "amd64"
}

variable "ECR_SLUG" {
default = "123456789012.dkr.ecr.us-east-1.amazonaws.com/myapp"
}

variable "GHCR_SLUG" {
default = "ghcr.io/myorg/myapp"
}

target "image" {
context = "."
dockerfile = "Dockerfile"
platforms = ["linux/${ARCH}"]
args = {
PYTHON_VERSION = PYTHON_VERSION
}
tags = [
# ECR tags
"${ECR_SLUG}:${PYTHON_VERSION}-${TAG}-${ARCH}",
"${ECR_SLUG}:${PYTHON_VERSION}-${ARCH}",
# GHCR tags
"${GHCR_SLUG}:${PYTHON_VERSION}-${TAG}-${ARCH}",
"${GHCR_SLUG}:${PYTHON_VERSION}-${ARCH}"
]
cache-from = ["type=registry,ref=${ECR_SLUG}:cache-${PYTHON_VERSION}-${ARCH}"]
cache-to = ["type=registry,ref=${ECR_SLUG}:cache-${PYTHON_VERSION}-${ARCH},mode=max"]
}
```
```
PYTHON_VERSION = "3.9"
```
```
PYTHON_VERSION = "3.10"
```
```
PYTHON_VERSION = "3.11"
```
```
PYTHON_VERSION = "3.12"
```
```bash
pipeline:
name: Multi-Arch Multi-Registry Build
identifier: multi_arch_build
projectIdentifier: my_project
orgIdentifier: default
stages:
# Stage 1: Setup authentication
  - stage:
name: Setup Docker Config
identifier: Setup
type: CI
spec:
cloneCodebase: false
platform:
os: Linux
arch: Amd64
runtime:
type: Cloud
spec: {}
execution:
steps:
# Get AWS credentials via OIDC
       - step:
type: Plugin
name: AWS OIDC
identifier: AWS_OIDC
spec:
connectorRef: account.harnessImage
image: plugins/aws-oidc:latest
settings:
iamRoleArn: arn:aws:iam::123456789012:role/harness-ci-role
role_session_name: harness-buildx
duration: "3600"

# Get ECR login token
       - step:
type: Run
name: Get ECR Token
identifier: Get_ECR_Token
spec:
connectorRef: account.harnessImage
image: amazon/aws-cli
shell: Sh
command: |
export AWS_ACCESS_KEY_ID=<+execution.steps.AWS_OIDC.output.outputVariables.AWS_ACCESS_KEY_ID>
export AWS_SECRET_ACCESS_KEY=<+execution.steps.AWS_OIDC.output.outputVariables.AWS_SECRET_ACCESS_KEY>
export AWS_SESSION_TOKEN=<+execution.steps.AWS_OIDC.output.outputVariables.AWS_SESSION_TOKEN>
export AWS_REGION=us-east-1
export ECR_TOKEN=$(aws ecr get-login-password --region us-east-1)
outputVariables:
           - name: ECR_TOKEN
type: Secret
value: ECR_TOKEN

# Create Docker config JSON with multi-registry auth
       - step:
type: Run
name: Create Docker Config
identifier: Create_Docker_Config
spec:
shell: Sh
command: |
# Calculate base64-encoded auth for each registry
ECR_AUTH=$(echo -n "AWS:<+execution.steps.Get_ECR_Token.output.outputVariables.ECR_TOKEN>" | base64 -w 0)
GHCR_AUTH=$(echo -n "<+secrets.getValue("github_username")>:<+secrets.getValue("github_token")>" | base64 -w 0)

# Create Docker config JSON
echo "{\"auths\":{\"ghcr.io\":{\"auth\":\"$GHCR_AUTH\"},\"123456789012.dkr.ecr.us-east-1.amazonaws.com\":{\"auth\":\"$ECR_AUTH\"}}}" > docker-config.json

# Export as single-line JSON (required for passing as variable)
export DOCKER_CONFIG_JSON="$(tr -d '\n' < docker-config.json)"

echo "$DOCKER_CONFIG_JSON"
outputVariables:
           - name: DOCKER_CONFIG_JSON
type: Secret
value: DOCKER_CONFIG_JSON

# Stage 2: Parallel builds for AMD64 and ARM64
  - parallel:
# AMD64 builds
    - stage:
name: Build AMD64
identifier: Build_AMD64
type: CI
spec:
cloneCodebase: true
platform:
os: Linux
arch: Amd64
runtime:
type: Cloud
spec: {}
execution:
steps:
         - step:
type: Plugin
name: Build Python <+matrix.version>
identifier: build_python
spec:
connectorRef: account.harnessImage
image: plugins/buildx
settings:
bake_file: docker-bake.hcl
builder_driver: docker-container
bake_options: "-f;<+matrix.version>.hcl;image"
config: <+pipeline.stages.Setup.spec.execution.steps.Create_Docker_Config.output.outputVariables.DOCKER_CONFIG_JSON>
strategy:
matrix:
version:
              - "3.9"
              - "3.10"
              - "3.11"
              - "3.12"
envVariables:
ECR_SLUG: "123456789012.dkr.ecr.us-east-1.amazonaws.com/myapp"
GHCR_SLUG: "ghcr.io/myorg/myapp"
TAG: "0.0.1"
ARCH: "amd64"

# ARM64 builds
    - stage:
name: Build ARM64
identifier: Build_ARM64
type: CI
spec:
cloneCodebase: true
platform:
os: Linux
arch: Arm64
runtime:
type: Cloud
spec: {}
execution:
steps:
         - step:
type: Plugin
name: Build Python <+matrix.version>
identifier: build_python
spec:
connectorRef: account.harnessImage
image: plugins/buildx
settings:
bake_file: docker-bake.hcl
builder_driver: docker-container
bake_options: "-f;<+matrix.version>.hcl;image"
config: <+pipeline.stages.Setup.spec.execution.steps.Create_Docker_Config.output.outputVariables.DOCKER_CONFIG_JSON>
strategy:
matrix:
version:
              - "3.9"
              - "3.10"
              - "3.11"
              - "3.12"
envVariables:
ECR_SLUG: "123456789012.dkr.ecr.us-east-1.amazonaws.com/myapp"
GHCR_SLUG: "ghcr.io/myorg/myapp"
TAG: "0.0.1"
ARCH: "arm64"

# Stage 3: Create multi-arch manifests
  - stage:
name: Create Manifests
identifier: Create_Manifests
type: CI
spec:
cloneCodebase: false
platform:
os: Linux
arch: Amd64
runtime:
type: Cloud
spec: {}
execution:
steps:
       - step:
type: Run
name: Create Multi-Arch Manifest
identifier: create_manifest
spec:
connectorRef: account.harnessImage
image: docker:cli
shell: Sh
command: |
set -Eeuo pipefail

# Write Docker config for authentication
mkdir -p $HOME/.docker
printf '%s' '<+pipeline.stages.Setup.spec.execution.steps.Create_Docker_Config.output.outputVariables.DOCKER_CONFIG_JSON>' > $HOME/.docker/config.json

VERSION="<+matrix.version>"
echo "Creating multi-arch manifests for Python ${VERSION}..."

# Install buildx if not available (required for imagetools command)
if ! docker buildx version >/dev/null 2>&1; then
echo "Installing buildx plugin..."
mkdir -p ~/.docker/cli-plugins
ARCH=$(uname -m)
[ "$ARCH" = "x86_64" ] && B_ARCH=amd64 || B_ARCH=arm64
wget -qO ~/.docker/cli-plugins/docker-buildx \

"https://github.com/docker/buildx/releases/download/v0.12.0/buildx-v0.12.0.linux-${B_ARCH}"
chmod +x ~/.docker/cli-plugins/docker-buildx
fi

# Create or use builder
docker buildx create --name harness-merge --use 2>/dev/null || docker buildx use harness-merge

# Create manifests for both registries
for REG in "$ECR_SLUG" "$GHCR_SLUG"; do
echo "Creating ${REG}:${VERSION}-${TAG} ..."
docker buildx imagetools create \

-t "${REG}:${VERSION}-${TAG}" \

"${REG}:${VERSION}-${TAG}-amd64" \

"${REG}:${VERSION}-${TAG}-arm64"

echo "Creating ${REG}:${VERSION} ..."
docker buildx imagetools create \

-t "${REG}:${VERSION}" \

"${REG}:${VERSION}-amd64" \

"${REG}:${VERSION}-arm64"

echo "Verifying ${REG}:${VERSION}-${TAG} ..."
docker buildx imagetools inspect "${REG}:${VERSION}-${TAG}"
done
envVariables:
ECR_SLUG: "123456789012.dkr.ecr.us-east-1.amazonaws.com/myapp"
GHCR_SLUG: "ghcr.io/myorg/myapp"
TAG: "0.0.1"
strategy:
matrix:
version:
            - "3.9"
            - "3.10"
            - "3.11"
            - "3.12"
properties:
ci:
codebase:
connectorRef: my_github_connector
repoName: my-app
build: <+input>
```
```