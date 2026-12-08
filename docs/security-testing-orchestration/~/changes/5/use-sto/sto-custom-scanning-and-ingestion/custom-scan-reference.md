---
title: "custom-scan-reference"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md
depth: 6
in_degree: 41
out_degree: 36
images_b64: 0
---
### Important notes for Custom Scan stepsDirect link to heading(important-notes-for-custom-scan-steps)
- To configure a Custom Scan step, you add a set of key-value pairs in the **Settings** field. The key and value strings you need to specify, such as `product_name` and `orchestratedScan`, are case-sensitive.
- You need to if you're running an `orchestratedScan` or `dataLoad` scan in a Kubernetes or Docker build infrastructure.
- You need to run the if you need to run a Docker-in-Docker step, or if you need to add trusted certificates to your scan images at runtime.
- The following topics contain useful information for setting up scanner integrations in STO:
 - [What's supported in STO](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/sto-deployments.md)
 - [Security Testing Orchestration FAQs](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/faqs.md)
 - [Optimize STO pipelines](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/optimize-sto-pipelines.md)

### Workflow descriptionsDirect link to heading(workflow-descriptions)

Orchestration/extraction workflows

This workflow applies to scanner integrations that support [`orchestratedScan`](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/run-an-orchestrated-scan-in-sto.md) or [`dataLoad`](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/extraction-scans.md) scan modes.
1. Add a **Build** or **Security** stage to your pipeline.
2. If you're scanning a code repository, set up your [codebase](../../../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md).
3. Add a [Custom Scan](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md) step.
4. Review the for additional requirements and relevant information.
If you're setting up a scan on a Kubernetes or Docker build infrastructure, you need to add a to the stage.
5. Add the relevant `key:value` pairs to **Settings**.

Ingestion workflows

This workflow applies to scanner integrations that support Ingestion mode.
1. Add a Build or Security stage to your pipeline.
2. Add a Run step and set it up to save your scan results to a shared folder.
For more information, go to [Run an ingestion scan in an STO Pipeline](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md).
3. Add a [Custom Scan](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md) step.
4. Review the for additional requirements and relevant information.
5. Add the relevant `key:value` pairs to **Settings**.

### Custom Scan settings referenceDirect link to heading(custom-scan-settings-reference)

To set up a scanner, you add key-value pairs under **Settings**. The following sections describe the different settings and requirements.

Scanner configuration in a Custom Scan step
- step: type: Security name: custom\_scan\_xray identifier: custom\_scan\_xray spec: privileged: true settings: policy\_type: ingestionOnly scan\_type: containerImage product\_name: xray product\_config\_name: default target\_name: YOUR\_REPO/YOUR\_IMAGE target\_variant: YOUR\_TAG ingestion\_file: /shared/scan\_results/xray2.json

#### Scanner settingsDirect link to heading(scanner-settings)

These settings are required for most scanners. For more information, go to the reference for the scanner integration you're setting up.
Supported scanners that use a Custom Scan step

The scanner name. This is required for all Custom Scan steps.

**Key**

**Value**

Go to the relevant step configuration.

The target type to scan.

Must be one of the following. For supported values, go to the relevant step configuration.

The [scan mode](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/sto-workflows-overview.md) to use.

Required for most scanner integrations.

For supported values, go to the relevant step configuration.

#### Target and variantDirect link to heading(target-and-variant)

Every Custom Scan step needs a [target and baseline](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md).
A user-defined label for the code repository, container, application, or configuration to scan. Specify a unique, descriptive name. This makes it much easier to navigate your scan results in the STO UI.

A [user-defined label](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md) for the branch, tag, or other target variant to scan.

#### Code repositoriesDirect link to heading(code-repositories)

These settings apply to Custom Scan steps when both of these conditions are true:
1. The `policy_type` is `orchestratedScan` or `dataLoad`.
2. The `scan_type` is `repository`.
The name of the repo to scan. To specify the repo URL, edit the [Codebase Config object](../../../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md) in the Harness pipeline.

In most cases, this should match the repo name used in your Git provider.

The branch that gets reported in STO for the ingested results. In most cases, this field should match the name of the Git branch that is getting scanned.

You can specify a hardcoded string or use a variable such as `<+codebase.branch>` to specify the branch at runtime. For more information, go to [CI codebase variables reference](../../../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/built-in-cie-codebase-variables-reference.md).

#### Container imageDirect link to heading(container-image)
1. The `policy_type` is `orchestratedScan` or `dataLoad`.
2. The `scan_type` is `containerImage`.
The registry type where the image is stored. Specify one of the following:

Scan a local image built and stored within the context of the current stage \(via `/var/run/docker.sock` registered as a stage level volume mount\).

A registry that uses the Docker Registry v2 API such as [Docker Hub](https://docs.docker.com/registry/spec/api/), [Google Container Registry](https://cloud.google.com/container-registry), or [Google Artifact Registry](https://cloud.google.com/artifact-registry).

[JFrog Docker Registry](https://jfrog.com/container-registry/).

[Amazon Container Registry](https://aws.amazon.com/ecr/).

The URL of the registry that contains the image to scan. Examples include:

The image name. For non-local images, you also need to specify the image repository. Example: `jsmith/myalphaservice`

The image tag. Examples: `latest`, `1.2.3`

Your access Id to the image registry.

The password or access token used to log in to the image registry. In most cases this is a password or an API key.

You should create a Harness text secret with your encrypted token and reference the secret using the format `<+secrets.getValue("container-access-id")>`. For more information, go to [Add and Reference Text Secrets](../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md).

**AWS region**

The region where the image to scan is located, as defined by the cloud provider such as AWS.

#### Application instancesDirect link to heading(application-instances)
1. The `policy_type` is `orchestratedScan` or `dataLoad`.
2. The `scan_type` is `instance`.
Domain of the application instance to scan. You can include the full path to the app in this field, or split the full path between the `instance_domain` and the `instance_path` settings. Example: `https://myapp.io/portal/us`

Path to append to the application instance domain, if you're splitting the full path between the `instance_domain` and the `instance_path` settings. For example, you might specify the domain as `https://myapp.io` and the path as `/portal/us`.

One of the following: `HTTPS` is the default.

The TCP port used by the scanned app.

The username for authenticating with the scanned app.

You should create a Harness text secret with your encrypted password and reference the secret using the format `<+secrets.getValue("container-access-id")>`. For more information, go to [Add and reference text secrets](../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md).

#### ConfigurationsDirect link to heading(configurations)

The following settings apply to scanners where the `scan_type` is `configuration`.

**Configuration access**

You can use these settings to access your configuration.

You should create [Harness text secrets](../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) with your encrypted access token and access it using the format `<+secrets.getValue("my-secret")>`.

#### Ingestion fileDirect link to heading(ingestion-file)

This setting applies to Custom Scan steps when the `policy_type` is [`ingestionOnly`](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md).

The path to your scan results when running an [Ingestion scan](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md), for example `/shared/scan_results/myscan.latest.sarif`.
- The data file must be in a for the scanner.
- The data file must be accessible to the scan step. It's good practice to save your scan results to a in your stage. In the visual editor, go to the stage where you're running the scan. Then go to **Overview** > **Shared Paths**. You can also add the path to the YAML stage definition like this:

#### Fail on SeverityDirect link to heading(fail-on-severity)

If the scan finds any vulnerability with the specified [severity level](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/severities.md) or higher, the pipeline fails automatically. `NONE` means do not fail on severity.

For more information, go to:
- [STO workflows for blocking builds and PRs](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/stop-builds-based-on-scan-results/stop-pipelines-overview.md).
- [Exemptions to override Fail on Severity thresholds for specific issues in STO](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-exempt-issues/exemption-workflows.md)

### Additional ConfigurationDirect link to heading(additional-configuration)

The fields under **Additional Configuration** vary based on the type of infrastructure. Depending on the infrastructure type selected, some fields may or may not appear in your settings. Below are the details for each field
- Override Security Test Image
### Advanced settingsDirect link to heading(advanced-settings)

In the **Advanced** settings, you can use the following options:
- [Conditional Execution](../../../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md)
- [Failure Strategy](../../../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)
- [Looping Strategy](../../../../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md)
- [Policy Enforcement](../../../../../../harness-platform/use-harness-platform/governance/policy-as-code/harness-governance-overview.md)

| [Previous Custom Scanning and Ingestion](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion.md) | [Next Custom Ingest step for other scanners](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-ingest-reference.md) |

Last updated 1 month ago

Was this helpful?
```
product_name
```
```
scan_type
```
```
containerImage
```
```
repository
```
```
instance
```
```
configuration
```
```
policy_type
```
```
orchestratedScan
```
```
ingestionOnly
```
```
dataLoad
```
```
product_config_name
```
```
target_name
```
```
target_variant
```
```
repository_project
```
```
repository_branch
```
```
container_type
```
```
local_image
```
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
```
instance_domain
```
```
instance_path
```
```
instance_protocol
```
```
HTTPS
```
```
HTTP
```
```
instance_port
```
```
instance_username
```
```
instance_password
```
```
configuration_type
```
```
aws_account
```
```
configuration_region
```
```
configuration_environment
```
```
configuration_access_id
```
```
configuration_access_token
```
```
ingestion_file
```
```
  - stage:
   spec:
    sharedPaths:
     - /shared/scan_results
```
```
fail_on_severity
```
```
CRITICAL
```
```
MEDIUM
```
```
LOW
```
```
INFO
```
```
NONE
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The **Custom Scan** step enables you to configure supported scanners that don't yet have their own dedicated step in the Harness Step Library.

Supported scanners that use a Custom Scan step
<details>
<summary>Menu</summary>

- [Clair](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/clair-scanner-reference.md)
- [Data Theorem](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/data-theorem-scanner-reference.md)
- [Docker Content Trust](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/docker-content-trust-dct-scanner-reference.md)
- [Fortify Static Code Analyzer](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/fortify-scanner-reference.md)
- [Fortify on Demand](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/fortify-on-demand-scanner-reference.md)
- [HCL AppScan](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/hql-appscan-scanner-reference.md)
- [Metasploit](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/metasploit-scanner-reference.md)
- [Nessus](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/nessus-scanner-reference.md)
- [Nexus](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/nexus-scanner-reference.md)
- [OpenVAS](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/openvas-scanner-reference.md)
- [Qualys Web Application Scanning](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/qualys-web-app-scanner-reference.md)
- [Reapsaw](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/reapsaw-scanner-reference.md)
- [ScoutSuite](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/scoutsuite-scanner-reference.md)
- [Tenable](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/tenable-scanner-reference.md)
- [Veracode](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/veracode-scanner-reference.md)
- [JFrog Xray](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/xray-scanner-reference.md)

</details>
