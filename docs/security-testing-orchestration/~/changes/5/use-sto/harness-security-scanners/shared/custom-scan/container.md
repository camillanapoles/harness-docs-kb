---
title: "container"
path: /security-testing-orchestration/~/changes/5/use-sto/harness-security-scanners/shared/custom-scan/container.md
depth: 8
in_degree: 1
out_degree: 1
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

These settings apply to Custom Scan steps when both of these conditions are true:
1. The `policy_type` is `orchestratedScan` or `dataLoad`.
2. The `scan_type` is `containerImage`.
**Key**

```
container_type
```
**Value**

The registry type where the image is stored. Specify one of the following:

Scan a local image built and stored within the context of the current stage \(via `/var/run/docker.sock` registered as a stage level volume mount\).

```
local_image
```
A registry that uses the Docker Registry v2 API such as [Docker Hub](https://docs.docker.com/registry/spec/api/), [Google Container Registry](https://cloud.google.com/container-registry), or [Google Artifact Registry](https://cloud.google.com/artifact-registry).

[JFrog Docker Registry](https://jfrog.com/container-registry/).

[Amazon Container Registry](https://aws.amazon.com/ecr/).

The URL of the registry that contains the image to scan. Examples include:

The image name. For non-local images, you also need to specify the image repository. Example: `jsmith/myalphaservice`

The image tag. Examples: `latest`, `1.2.3`

Your access Id to the image registry.

The password or access token used to log in to the image registry. In most cases this is a password or an API key.

You should create a Harness text secret with your encrypted token and reference the secret using the format `<+secrets.getValue("container-access-id")>`. For more information, go to [Add and Reference Text Secrets](../../../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md).

**AWS region**

The region where the image to scan is located, as defined by the cloud provider such as AWS.

Last updated 1 month ago

Was this helpful?

```
docker_v2
```
```
jfrog_artifactory
```
```
aws_ecr
```
```
container_domain
```
```
docker.io
```
```
app.harness.io/registry
```
```
us-east1-docker.pkg.dev
```
```
container_project
```
```
container_tag
```
```
container_access_id
```
```
container_access_token
```
```
container_region
```