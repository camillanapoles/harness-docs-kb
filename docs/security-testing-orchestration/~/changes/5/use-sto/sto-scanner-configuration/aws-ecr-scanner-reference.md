---
title: "aws-ecr-scanner-reference"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/aws-ecr-scanner-reference.md
depth: 6
in_degree: 8
out_degree: 14
images_b64: 1
---
### Important notes for running AWS ECR scans in STODirect link to heading(important-notes-for-running-aws-ecr-scans-in-sto)
- You can utilize custom STO scan images and pipelines to run scans as a non-root user. For more details, refer [Configure your pipeline to use STO images from private registry](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/configure-pipeline-to-use-sto-images-from-private-registry.md).
- STO supports three different approaches for loading self-signed certificates. For more information, refer .

The following topics contain useful information for setting up scanner integrations in STO:
- [What's supported in STO](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/sto-deployments.md)
- [Security Testing Orchestration FAQs](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/faqs.md)
- [Optimize STO pipelines](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/optimize-sto-pipelines.md)

### AWS ECR step settings for STO scansDirect link to heading(aws-ecr-step-settings-for-sto-scans)

The recommended workflow is to add an AWS ECR step to a Security or Build stage and then configure it as described below.

#### ScanDirect link to heading(scan)

**Scan Mode**
- **Extraction** Configure the step to and then ingest, normalize, and deduplicate the data.

**Scan Configuration**

The predefined configuration to use for the scan. All scan steps have at least one configuration.

#### TargetDirect link to heading(target)

**Type**
- **Container Image** Scan the layers, libraries, and packages in a container image.

**Target and Variant Detection**

When **Auto** is enabled for container images, the step detects the target and variant using the **Container Image Name** and **Tag/Digest** defined in the step or runtime input.

Note the following:
- **Auto** is not available when the **Scan Mode** is **Ingestion**.
- By default, **Auto** is selected when you add the step. You can change this setting if needed.

**Name**

The identifier for the [target](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md), such as `codebaseAlpha` or `jsmith/myalphaservice`. Descriptive target names make it much easier to navigate your scan data in the STO UI.

It is good practice to for every target.

**Variant**

The identifier for the specific variant to scan. This is usually the branch name, image tag, or product version. Harness maintains a historical trend for each variant.

#### Container imageDirect link to heading(container-image)

**Type \(*****orchestration*****\)**

The registry type where the image is stored:
- **Docker v2** A registry that uses the Docker Registry v2 API such as [Docker Hub](https://docs.docker.com/registry/spec/api/), [Google Container Registry](https://cloud.google.com/container-registry), or [Google Artifact Registry](https://cloud.google.com/artifact-registry). STO will automatically pull and scan the container image or OCI/Docker archive.
- [**AWS ECR**](https://aws.amazon.com/ecr/) Set your AWS ECR connector with image details. STO will automatically pull and scan the container image or OCI/Docker archive.
- [**Jfrog Artifactory**](https://jfrog.com/artifactory/) Set your Jfrog Artifactory connector with image details. STO will automatically pull and scan the container image or OCI/Docker archive.
- **Local Image in this Stage** Scan a local image built and stored within the context of the current stage \(via `/var/run/docker.sock` registered as a stage level volume mount\). For this, you will need to as a background step. STO will identify and scan the container image matching the step configuration inside the Docker-in-Docker background within that stage.
- **Local OCI/Docker archive in this Stage** Scan an OCI or Docker archive created and stored within the current stage. STO will scan the archive based on the path configured in the workspace field during the step. Ensure that the path to which the archive is saved is a shared volume mount.

**Domain \(*****extraction*****\)**

The URL of the registry that contains the image to scan. Examples include:
- `docker.io`
- `app.harness.io/registry`
- `us-east1-docker.pkg.dev`

The image name. For non-local images, you also need to specify the image repository. Example: `jsmith/myalphaservice`

**Tag/Digest**

The image tag or digest. Examples: `latest`, `1.2.3`, `@sha256:abc123...`

**Region**

The region where the image to scan is located, as defined by the cloud provider such as AWS.

#### AuthenticationDirect link to heading(authentication)

**Access ID \(*****orchestration*****\)**

The username to log in to the scanner.

**Access Token**

The access token to log in to the scanner. This is usually a password or an API key.

You should create a Harness text secret with your encrypted token and reference the secret using the format `<+secrets.getValue("my-access-token")>`. For more information, go to [Add and Reference Text Secrets](../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md).

**Session Token**

To enable session-based authentication with AWS, for example, you can pass AWS session token using the key `CONTAINER_SESSION_TOKEN` with a [Harness text secret](../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) of your token.

![][img-1]

Add shared path for scan results

**Access Region**

The AWS region of the image to scan.

#### Log LevelDirect link to heading(log-level)

The minimum severity of the messages you want to include in your scan logs. You can specify one of the following:
- **DEBUG**
- **INFO**
- **WARNING**
- **ERROR**

#### Fail on SeverityDirect link to heading(fail-on-severity)

Every STO scan step has a **Fail on Severity** setting. If the scan finds any vulnerability with the specified [severity level](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/severities.md) or higher, the pipeline fails automatically. You can specify one of the following:
- `CRITICAL`
- `HIGH`
- `MEDIUM`
- `LOW`
- `INFO`
- `NONE` — Do not fail on severity

The YAML definition looks like this: `fail_on_severity : critical # | high | medium | low | info | none`

#### Additional ConfigurationDirect link to heading(additional-configuration)

The fields under **Additional Configuration** vary based on the type of infrastructure. Depending on the infrastructure type selected, some fields may or may not appear in your settings. Below are the details for each field
- Override Security Test Image
#### Advanced settingsDirect link to heading(advanced-settings)

In the **Advanced** settings, you can use the following options:
- [Conditional Execution](../../../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md)
- [Failure Strategy](../../../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)
- [Looping Strategy](../../../../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md)
- [Policy Enforcement](../../../../../../harness-platform/use-harness-platform/governance/policy-as-code/harness-governance-overview.md)

### Proxy settingsDirect link to heading(proxy-settings)

This step supports private network connectivity if you're using Harness Cloud infrastructure. For information on connectivity options, see [IP allowlisting](../../../../../../harness-platform/use-harness-platform/references/network-and-security/ip-allowlisting.md). When using proxy configurations, the `HTTPS_PROXY` and `HTTP_PROXY` variables are automatically set to route traffic through the secure tunnel. If there are specific addresses that you want to bypass the proxy, you can define those in the `NO_PROXY` variable. This can be configured in the **Settings** of your step.

If you need to configure a different proxy, you can manually set the `HTTPS_PROXY`, `HTTP_PROXY`, and `NO_PROXY` variables in the **Settings** of your step.

**Definitions of Proxy variables:**
- `HTTPS_PROXY`: Specify the proxy server for HTTPS requests, example `https://sc.internal.harness.io`
- `HTTP_PROXY`: Specify the proxy server for HTTP requests, example `http://sc.internal.harness.io`
- `NO_PROXY`: Specify the domains as comma-separated values that should bypass the proxy. This allows you to exclude certain traffic from being routed through the proxy.

| [Previous Tutorial: Container image scans with Aqua Trivy](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/trivy/container-scan-aqua-trivy.md) | [Next AWS Security Hub step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/aws-security-hub-scanner-reference.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can scan your container images and extract scan results from [Amazon Elastic Container Registry \(ECR\)](https://docs.aws.amazon.com/AmazonECR/latest/userguide/what-is-ecr.md).

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
