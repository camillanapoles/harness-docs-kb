---
title: "artifact-scans-with-wiz"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/wiz/artifact-scans-with-wiz.md
depth: 7
in_degree: 7
out_degree: 20
images_b64: 1
---
### Important notes for running Wiz scans in STODirect link to heading(important-notes-for-running-wiz-scans-in-sto)
- You can set up your STO scan images and pipelines to run scans as non-root and establish trust for your proxies using custom certificates. For more information, go to [Configure your pipeline to use STO images from private registry](../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/configure-pipeline-to-use-sto-images-from-private-registry.md).
- If you use Wiz for Gov or GovCloud on Linux/macOS, configure `WIZ_ENV` environment variable in your wiz stage settings.
 - For `app.wiz.us` \(Wiz for Gov, FedRAMP\), set `WIZ_ENV=fedramp`.
 - For `gov.wiz.io` \(GovCloud\), set `WIZ_ENV=gov`.

![Configure WIZ_ENV in stage settings for Wiz for Gov and GovCloud][img-1]

Click to view full size

The following topics contain useful information for setting up scanner integrations in STO:
- [What's supported in STO](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/sto-deployments.md)
- [Security Testing Orchestration FAQs](../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/faqs.md)
- [Optimize STO pipelines](../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/optimize-sto-pipelines.md)

### Set-up workflowsDirect link to heading(set-up-workflows)

Orchestration scans for artifacts

The setup process for Kubernetes and Docker build infrastructures has a few additional steps and requirements.

**Prerequisites**
- A [Kubernetes](../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/k8s-build-infrastructure/set-up-a-kubernetes-cluster-build-infrastructure.md) or [Docker](../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/define-a-docker-build-infrastructure.md) build infrastructure
- [Harness text secrets](../../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) if your image registry requires an access ID and access token
- [Harness text secrets](../../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) for your `client-id` and `client-secret` to authenticate with the Wiz CLI

**Add a Docker-in-Docker background step**

This is required for orchestrated image scans on Kubernetes or Docker build infrastructures.

**Add the Wiz scanner**

Do the following:
1. Add a CI Build or Security stage to your pipeline.
2. Add a Wiz step to the stage.

**Set up the Wiz scanner**

**Required settings**
1. = **Orchestration**
2. = **Container image**
3. = **Auto**
4. Container image:
  1.
  2. — Required only if you're using a registry with a non-standard domain, such as a private registry.
  3. — for example, `jsmith/myimage`
  4. — for example, `latest`
  5. — Required only if the registry requires authentication:
   1. as a Harness secret
   2. as a Harness secret
5. Authentication:
  1. as a Harness secret. This is your `client-id` to authenticate with the Wiz CLI.
  2. as a Harness secret. This is your `client-secret` to authenticate with the Wiz CLI.

**Optional settings**
- [Harness text secrets](../../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) if your image registry requires an access Id and access token
- [Harness text secrets](../../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) for your `client-id` and `client-secret` to authenticate with the Wiz CLI
1. Add a Build or Security stage to your pipeline.
2. Add a Wiz step to the stage.
1. = **Orchestration**
2. = **Container image**
3. = **Auto**
4. Container image:
  1.
  2. — Required only if you're using a registry with a non-standard domain, such as a private registry
  3. — for example, `jsmith/myimage`
  4. — for example, `latest`
  5. Authentication — Required only if the registry requires authentication:
   1. as a Harness secret
   2. as a Harness secret
5. Authentication:
  1. as a Harness secret. This is your `client-id` to authenticate with the Wiz CLI.
  2. as a Harness secret. This is your `client-secret` to authenticate with the Wiz CLI.
- — Stop the pipeline if the scan detects any issues at a specified severity or higher.
- — Useful for debugging.

Ingestion scans for artifacts

Harness STO can ingest both JSON and SARIF data from Wiz, but Harness recommends publishing to JSON because this format includes more detailed information.

**Add a shared path for your scan results**
1. Add a Build or Security stage to your pipeline.
2. In the stage **Overview**, add a shared path such as `/shared/scan_results`.

**Copy scan results to the shared path**

There are two primary workflows to do this:
- Add a Run step that runs a Wiz scan from the command line and then copies the results to the shared path.
- Copy results from a Wiz scan that ran outside the pipeline.

For more information and examples, go to [Ingestion scans](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md).

Add a Wiz step to the stage and set it up as follows.
1. = **Ingestion**
2. = **Container Image**
3. — Usually the image name, such as `jsmith/myimage`
4. — Usually the image tag, such as `latest`. You can also use a [runtime input](../../../../../../../harness-platform/use-harness-platform/variables-and-expressions/runtime-input-usage.md) and specify the tag at runtime.
5. — For example, `/shared/scan_results/wiz-scan.json`

### Wiz step settings referenceDirect link to heading(wiz-step-settings-reference)

The recommended workflow is to add a Wiz step to a Security Tests or CI Build stage and then configure it as described below.

#### ScanDirect link to heading(scan)

**Scan Mode**
- **Orchestration** Configure the step to [run a scan](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/run-an-orchestrated-scan-in-sto.md) and then ingest, normalize, and deduplicate the results.
- **Ingestion** Configure the step to [read scan results from a data file](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md) and then ingest, normalize, and deduplicate the data.

#### TargetDirect link to heading(target)

**Type**
- **Container Image** Scan the layers, libraries, and packages in a container image.

**Target and Variant Detection**

When **Auto** is enabled for container images, the step detects the target and variant using the **Container Image Name** and **Tag/Digest** defined in the step or runtime input.

Note the following:
- **Auto** is not available when the **Scan Mode** is **Ingestion**.
- By default, **Auto** is selected when you add the step. You can change this setting if needed.

**Name**

The identifier for the [target](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md) such `jsmith/myalphaservice`. Descriptive target names make it much easier to navigate your scan data in the STO UI.

It is good practice to for every target.

**Variant**

The identifier for the specific variant to scan. This is usually the branch name, image tag, or product version. Harness maintains a historical trend for each variant.

**Workspace**

The workspace path on the pod running the scan step. The workspace path is `/harness` by default.

You can override this if you want to scan only a subset of the workspace. For example, suppose the pipeline publishes artifacts to a subfolder `/tmp/artifacts` and you want to scan these artifacts only. In this case, you can specify the workspace path as `/harness/tmp/artifacts`.

Additionally, you can specify individual files to scan as well. For instance, if you only want to scan a specific file like `/tmp/iac/infra.tf`, you can specify the workspace path as `/harness/tmp/iac/infra.tf`

#### Container imageDirect link to heading(container-image)

The registry type where the image is stored:
- **Docker v2** A registry that uses the Docker Registry v2 API such as [Docker Hub](https://docs.docker.com/registry/spec/api/), [Google Container Registry](https://cloud.google.com/container-registry), or [Google Artifact Registry](https://cloud.google.com/artifact-registry). STO will automatically pull and scan the container image or OCI/Docker archive.
- [**AWS ECR**](https://aws.amazon.com/ecr/) Set your AWS ECR connector with image details. STO will automatically pull and scan the container image or OCI/Docker archive.
- [**Jfrog Artifactory**](https://jfrog.com/artifactory/) Set your Jfrog Artifactory connector with image details. STO will automatically pull and scan the container image or OCI/Docker archive.
- **Local Image in this Stage** Scan a local image built and stored within the context of the current stage \(via `/var/run/docker.sock` registered as a stage level volume mount\). For this, you will need to as a background step. STO will identify and scan the container image matching the step configuration inside the Docker-in-Docker background within that stage.
- **Local OCI/Docker archive in this Stage** Scan an OCI or Docker archive created and stored within the current stage. STO will scan the archive based on the path configured in the workspace field during the step. Ensure that the path to which the archive is saved is a shared volume mount.

**Domain**

The URL of the registry that contains the image to scan. Examples include:
- `docker.io`
- `app.harness.io/registry`
- `us-east1-docker.pkg.dev`

The image name. For non-local images, you also need to specify the image repository. Example: `jsmith/myalphaservice`

**Tag/Digest**

The image tag or digest. Examples: `latest`, `1.2.3`, `@sha256:abc123...`

**Access ID**

The username to log in to the image registry.

**Access Token**

The access token used to log in to the image registry. This is usually a password or an API key.

You should create a Harness text secret with your encrypted token and reference the secret using the format `<+secrets.getValue("container-access-id")>`. For more information, go to [Add and Reference Text Secrets](../../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md).

#### Ingestion FileDirect link to heading(ingestion-file)

The path to your scan results when running an [Ingestion scan](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md), for example `/shared/scan_results/wiz.latest.json`.
- The data file must be in a for the scanner.
- The data file must be accessible to the scan step. It's good practice to save your results files to a in your stage. In the visual editor, go to the stage where you're running the scan. Then go to **Overview** > **Shared Paths**. You can also add the path to the YAML stage definition like this:

#### AuthenticationDirect link to heading(authentication)

This is your `client-id` to authenticate with the Wiz CLI.

This is your `client-secret` to authenticate with the Wiz CLI.

You should create a Harness text secret with your encrypted token and reference the secret using the format `<+secrets.getValue("my-access-token")>`. For more information, go to [Add and Reference Text Secrets](../../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md).

#### Log LevelDirect link to heading(log-level)

The minimum severity of the messages you want to include in your scan logs. You can specify one of the following:
- **DEBUG**
- **INFO**
- **WARNING**
- **ERROR**

#### Additional CLI flagsDirect link to heading(additional-cli-flags)

Use this field to run the scanner binary with additional flags supported by the external scanner.

Passing CLI flags is an advanced feature. Some flags might not work in the context of STO. You should test your flags and arguments thoroughly before you use them in your production environment.

#### Fail on SeverityDirect link to heading(fail-on-severity)

Every STO scan step has a **Fail on Severity** setting. If the scan finds any vulnerability with the specified [severity level](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/severities.md) or higher, the pipeline fails automatically. You can specify one of the following:
- `CRITICAL`
- `HIGH`
- `MEDIUM`
- `LOW`
- `INFO`
- `NONE` — Do not fail on severity

The YAML definition looks like this: `fail_on_severity : critical # | high | medium | low | info | none`

#### SettingsDirect link to heading(settings)

You can add more settings to the scan step as needed.

#### Additional ConfigurationDirect link to heading(additional-configuration)

The fields under **Additional Configuration** vary based on the type of infrastructure. Depending on the infrastructure type selected, some fields may or may not appear in your settings. Below are the details for each field
- Override Security Test Image
#### Advanced settingsDirect link to heading(advanced-settings)

In the **Advanced** settings, you can use the following options:
- [Conditional Execution](../../../../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md)
- [Failure Strategy](../../../../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)
- [Looping Strategy](../../../../../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md)
- [Policy Enforcement](../../../../../../../harness-platform/use-harness-platform/governance/policy-as-code/harness-governance-overview.md)

### View Wiz policy failuresDirect link to heading(view-wiz-policy-failures)

The Wiz policy failure results appear in the scan results as an `Info` level issue, categorized as `External Policy` Issue Type. Additionally, you can apply an OPA policy to fail the pipeline based on the policy failures. This can be achieved using the policy from the .

### Configure External Policy FailuresDirect link to heading(configure-external-policy-failures)

You can configure Harness STO to treat external policy failures as vulnerabilities. To do this, navigate to Account Settings, go to the Default Settings page, select Security Test Orchestration, and click the External Policy Failures setting.

Enable the external policy failures setting to map them to a selected severity level — `Critical`, `High`, `Medium`, or `Low` to treat them as vulnerabilities instead of `Info` level issues. This setting takes effect from the next pipeline execution.

This feature is behind the Feature flag `STO_EXTERNAL_POLICY_FAILURES_AS_VULNS`. Contact [Harness Support](mailto:support@harness.io) to enable this flag.

### Proxy settingsDirect link to heading(proxy-settings)

This step supports private network connectivity if you're using Harness Cloud infrastructure. For information on connectivity options, see [IP allowlisting](../../../../../../../harness-platform/use-harness-platform/references/network-and-security/ip-allowlisting.md). When using proxy configurations, the `HTTPS_PROXY` and `HTTP_PROXY` variables are automatically set to route traffic through the secure tunnel. If there are specific addresses that you want to bypass the proxy, you can define those in the `NO_PROXY` variable. This can be configured in the **Settings** of your step.

If you need to configure a different proxy, you can manually set the `HTTPS_PROXY`, `HTTP_PROXY`, and `NO_PROXY` variables in the **Settings** of your step.

**Definitions of Proxy variables:**
- `HTTPS_PROXY`: Specify the proxy server for HTTPS requests, example `https://sc.internal.harness.io`
- `HTTP_PROXY`: Specify the proxy server for HTTP requests, example `http://sc.internal.harness.io`
- `NO_PROXY`: Specify the domains as comma-separated values that should bypass the proxy. This allows you to exclude certain traffic from being routed through the proxy.

| [Previous Wiz](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/wiz.md) | [Next Wiz code repository scanning](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/wiz/repo-scans-with-wiz.md) |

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

You can easily set up a Wiz step to run automated scans in a Harness pipeline. This step scans the container image you specify using the Wiz CLI. Then it correlates, deduplicates, and ingests the scan results into STO. You can see your scan results in the [Vulnerabilities](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-security-issues/view-scan-results.md) tab of the pipeline execution.

**Wiz CLI Upgrade Notice**

The Wiz CLI will be upgraded from version `0.x` to `1.x`. Harness STO supports this upgrade transparently, and no pipeline changes are required. CLI version `0.x` will continue to work with existing credentials, while CLI version `1.x` requires new credentials. Credentials used with CLI `0.x` are not supported in CLI `v1.x`.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
