---
title: "aquasec-scanner-reference"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/aquasec-scanner-reference.md
depth: 6
in_degree: 8
out_degree: 13
images_b64: 1
---
### Aqua Security step settingsDirect link to heading(aqua-security-step-settings)

The recommended workflow is to add an **Aqua Security** step to a **Security** or **Build** stage and then configure it as described below.

#### ScanDirect link to heading(scan)

**Scan Mode**
- **Orchestration** Configure the step to [run a scan](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/run-an-orchestrated-scan-in-sto.md) and then ingest, normalize, and deduplicate the results.
- **Ingestion** Configure the step to [read scan results from a data file](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md) and then ingest, normalize, and deduplicate the data.

**Scan Configuration**

The predefined configuration to use for the scan. All scan steps have at least one configuration.

For the **Aqua Security** step, you have two configuration options:
- **Default**: Connects to your Aqua Security instance using an **Access Token** for authentication.
- **Self-Hosted**: Connects to your on-premises Aqua Security instance using a **Username and Password** for authentication.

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

**Domain**

The fully-qualified URL to the scanner.

**Access ID**

Enter the username for your on-premises Aqua Security instance. This field is visible only when you select the **Self-Hosted** scan configuration.

**Access Token**
- For the **Default** scan configuration, enter your Aqua Security access token.
- For the **Self-Hosted** scan configuration, enter the password associated with your Aqua Security username.

Always store sensitive credentials securely by creating a Harness text secret. Reference the secret in your configuration using the format `<+secrets.getValue("my-access-token")>`. For detailed steps, see [Add and Reference Text Secrets](../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md).

#### IngestionDirect link to heading(ingestion)

**Ingestion File**

The path to your scan results when running an [Ingestion scan](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md), for example `/shared/scan_results/myscan.latest.sarif`.
- The data file must be in a for the scanner.
- The data file must be accessible to the scan step. It's good practice to save your results files to a in your stage. In the visual editor, go to the stage where you're running the scan. Then go to **Overview** > **Shared Paths**. You can also add the path to the YAML stage definition like this:

#### Log LevelDirect link to heading(log-level)

The minimum severity of the messages you want to include in your scan logs. You can specify one of the following:
- **DEBUG**
- **INFO**
- **WARNING**
- **ERROR**

#### Additional CLI flagsDirect link to heading(additional-cli-flags)

Use this field to run the scanner binary with additional flags supported by the external scanner.

Passing additional CLI flags is an advanced feature. Harness recommends the following best practices:
- Test your flags and arguments thoroughly before you use them in your Harness pipelines. Some flags might not work in the context of STO.
- Don't add flags that are already used in the default configuration of the scan step.
To check the default configuration, go to a pipeline execution where the scan step ran with no additional flags. Check the log output for the scan step. You should see a line like this:
`Command [ scancmd -f json -o /tmp/output.json ]`
In this case, don't add `-f` or `-o` to **Additional CLI flags**.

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

### View AquaSec Assurance Policy violationsDirect link to heading(view-aquasec-assurance-policy-violations)

AquaSec Assurance Policy violations will appear in scan results as `Info` severity issues, with the issue type set to `EXTERNAL_POLICY`. Additionally, you can apply OPA policies in Harness STO to enforce or manage these failures. Additionally, you can apply an OPA policy to fail the pipeline based on the security assurance policy violations. This can be achieved using the policy from the .

![][img-1]

Select policy sample

### Configure External Policy FailuresDirect link to heading(configure-external-policy-failures)

You can configure Harness STO to treat external policy failures as vulnerabilities. To do this, navigate to Account Settings, go to the Default Settings page, select Security Test Orchestration, and click the External Policy Failures setting.

Enable the external policy failures setting to map them to a selected severity level — `Critical`, `High`, `Medium`, or `Low` to treat them as vulnerabilities instead of `Info` level issues. This setting takes effect from the next pipeline execution.

This feature is behind the Feature flag `STO_EXTERNAL_POLICY_FAILURES_AS_VULNS`. Contact [Harness Support](mailto:support@harness.io) to enable this flag.

| [Previous Anchore Enterprise step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/anchore-enterprise-scanner-reference.md) | [Next Aqua Trivy](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/trivy.md) |

Last updated 1 month ago

Was this helpful?
```
  - stage:
   spec:
    sharedPaths:
     - /shared/scan_results
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can scan your container images and ingest scan results from [Aqua Security Enterprise](https://www.aquasec.com/solutions/docker-container-security/).
- You can utilize custom STO scan images and pipelines to run scans as a non-root user. For more details, refer [Configure your pipeline to use STO images from private registry](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/configure-pipeline-to-use-sto-images-from-private-registry.md).
- STO supports three different approaches for loading self-signed certificates. For more information, refer .

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
