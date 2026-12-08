---
title: "mend-scanner-reference"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/mend-scanner-reference.md
depth: 6
in_degree: 7
out_degree: 14
images_b64: 1
---
### Mend step settingsDirect link to heading(mend-step-settings)

The recommended workflow is to add a Mend step to a Security or Build stage and then configure it as described below.

#### ScanDirect link to heading(scan)

**Scan Mode**
- **Orchestration** Configure the step to [run a scan](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/run-an-orchestrated-scan-in-sto.md) and then ingest, normalize, and deduplicate the results.
- **Extraction** Configure the step to and then ingest, normalize, and deduplicate the data.
- **Ingestion** Configure the step to [read scan results from a data file](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md) and then ingest, normalize, and deduplicate the data.

**Scan Configuration**

The predefined configuration to use for the scan. All scan steps have at least one configuration.
- **Default**: Uses the legacy Mend Unified Agent CLI with the V2 API. This configuration performs only **SCA \(Software Composition Analysis\)** for repositories and uses the legacy method for container image scanning.
- **SAST, SCA, Container**: Uses the newer Mend CLI with the V3 API. This configuration supports **SAST**, **SCA** for repositories, and **Container** for container image scanning.

#### TargetDirect link to heading(target)

**Type**
- **Repository** Scan a codebase repo.
In most cases, you specify the codebase using a code repo connector that connects to the Git account or repository where your code is stored. For information, go to [Configure codebase](../../../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md).
- **Container Image** Scan the layers, libraries, and packages in a container image.

**Target and variant detection**

When **Auto** is enabled for code repositories, the step detects these values using `git`:
- To detect the target, the step runs `git config --get remote.origin.url`.
- To detect the variant, the step runs `git rev-parse --abbrev-ref HEAD`. The default assumption is that the `HEAD` branch is the one you want to scan.

When **Auto** is enabled for container images, the step detects the target and variant using the **Container Image Name** and **Tag/Digest** defined in the step or runtime input.

Note the following:
- **Auto** is not available when the **Scan Mode** is **Ingestion**.
- By default, **Auto** is selected when you add the step. You can change this setting if needed.

**Name**

The identifier for the [target](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md), such as `codebaseAlpha` or `jsmith/myalphaservice`. Descriptive target names make it much easier to navigate your scan data in the STO UI.

It is good practice to for every target.

**Variant**

The identifier for the specific variant to scan. This is usually the branch name, image tag, or product version. Harness maintains a historical trend for each variant.

**Workspace \(*****repository*****\)**

The workspace path on the pod running the scan step. The workspace path is `/harness` by default.

You can override this if you want to scan only a subset of the workspace. For example, suppose the pipeline publishes artifacts to a subfolder `/tmp/artifacts` and you want to scan these artifacts only. In this case, you can specify the workspace path as `/harness/tmp/artifacts`.

Additionally, you can specify individual files to scan as well. For instance, if you only want to scan a specific file like `/tmp/iac/infra.tf`, you can specify the workspace path as `/harness/tmp/iac/infra.tf`

#### Ingestion FileDirect link to heading(ingestion-file)

The path to your scan results when running an [Ingestion scan](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md), for example `/shared/scan_results/myscan.latest.sarif`.
- The data file must be in a for the scanner.
- The data file must be accessible to the scan step. It's good practice to save your results files to a in your stage. In the visual editor, go to the stage where you're running the scan. Then go to **Overview** > **Shared Paths**. You can also add the path to the YAML stage definition like this:

#### AuthenticationDirect link to heading(authentication)

**Domain**

The fully-qualified URL to the scanner. The default is `https://saas.whitesourcesoftware.com/`.

**Enforce SSL**

The step and the scanner communicate over SSL by default. Set this to **false** to disable SSL \(not safe\).

**Access Id**

The user key for your Mend personal account: in the Mend UI, click the **Account Settings** button in the top right.

You should create a Harness text secret with your encrypted token and reference the secret using the format `<+secrets.getValue("my-mend-user-key")>`. For more information, go to [Add and Reference Text Secrets](../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md).

**Access Token**

The API key for your Mend organization.

This field is required. If you want to run a scan in an organization other than the default organization for your account, generate an Access Token in that specific organization. In the Mend UI, go to **Integration** > **Organization** > **API Key**.

You should create a Harness text secret with your encrypted token and reference the secret using the format `<+secrets.getValue("my-mend-org-api-key")>`. For more information, go to [Add and Reference Text Secrets](../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md).

#### Scan ToolDirect link to heading(scan-tool)

**Lookup Type**

You can specify the Mend product or project **By Token** or **By Name**.

**Product Name / Token**

The name or token of the [Mend product](https://docs.mend.io/bundle/sca_user_guide/page/understanding_organizations__products_and_projects.md#Product) that you want to scan.

This field is required for Orchestration and Extraction scans.

**Project Name / Token**

The name or token of the [Mend project](https://docs.mend.io/bundle/sca_user_guide/page/understanding_organizations__products_and_projects.md#Project) that you want to scan.

This field is required for Extraction scans.

**Include**

If you're running an orchestration scan on a code repository, you can use this setting to specify the files to include in the scan. By default, a Mend scan includes all files in the code repository.

This setting corresponds to the [**Includes** configuration parameter](https://docs.mend.io/bundle/unified_agent/page/unified_agent_configuration_parameters.md#General) for the Mend United Agent.

**Exclude**

If you're running an orchestration scan on a code repository, you can use this setting to specify the specific files to exclude from the scan. By default, a Mend scan includes all files in the code repository.

This setting corresponds to the [**excludes** configuration parameter](https://docs.mend.io/bundle/unified_agent/page/unified_agent_configuration_parameters.md#General) for the Mend United Agent.

#### Log LevelDirect link to heading(log-level)

The minimum severity of the messages you want to include in your scan logs. You can specify one of the following:
- **DEBUG**
- **INFO**
- **WARNING**
- **ERROR**

#### Additional CLI flagsDirect link to heading(additional-cli-flags)

Use this field to run the [Mend Unified Agent](https://docs.mend.io/bundle/unified_agent/page/unified_agent_configuration_parameters.md#General) with additional flags.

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

#### SettingsDirect link to heading(settings)

You can use this field to specify environment variables for your scanner.

#### Additional ConfigurationDirect link to heading(additional-configuration)

The fields under **Additional Configuration** vary based on the type of infrastructure. Depending on the infrastructure type selected, some fields may or may not appear in your settings. Below are the details for each field
- Override Security Test Image
Mend requires higher compute resources for orchestration. Recommended minimum resource limits:
- Memory: 16 GB
- CPU: 2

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

### Mend orchestration pipeline exampleDirect link to heading(mend-orchestration-pipeline-example)

The following pipeline shows an end-to-end orchestration workflow. The Mend step includes the settings needed to run this specific scan: , , , and .

![][img-1]

| [Previous HCL AppScan step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/hql-appscan-scanner-reference.md) | [Next Metasploit Framework step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/metasploit-scanner-reference.md) |

Last updated 1 month ago

Was this helpful?
```
  - stage:
   spec:
    sharedPaths:
     - /shared/scan_results
```
```
pipeline:
 projectIdentifier: STO
 orgIdentifier: default
 tags: {}
 properties:
  ci:
   codebase:
    connectorRef: CODEBASE_CONNECTOR
    build: <+input>
 stages:
  - stage:
    name: mend
    identifier: mend
    type: SecurityTests
    spec:
     cloneCodebase: true
     infrastructure:
      type: KubernetesDirect
      spec:
       connectorRef: K8S_DELEGATE_CONNECTOR
       namespace: harness-delegate-ng
       automountServiceAccountToken: true
       nodeSelector: {}
       os: Linux
     execution:
      steps:
       - step:
         type: Mend
         name: mend_orch
         identifier: mend_orch
         spec:
          mode: orchestration
          config: default
          target:
           name: secrets
           type: repository
           variant: master
          advanced:
           log:
            level: debug
          resources:
           limits:
            memory: 1Gi
          imagePullPolicy: Always
          auth:
           access_token: <+secrets.getValue("my-mend-organization-api-key")>
           domain: https://saas.whitesourcesoftware.com/agent
           ssl: true
           access_id: <+secrets.getValue("my-mend-user-key")>
          tool:
           product_name: secretsrepo
     caching:
      enabled: false
     sharedPaths:
      - ""
    variables:
     - name: runner_tag
      type: String
      description: ""
      required: false
      value: latest
 identifier: mend_secrets
 name: mend - secrets
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The **Mend step** in Harness STO enables you to scan both **code repositories** and **container images**. You can perform **SAST**, **SCA** and **Container** scans using the available scan modes: **Orchestration**, **Extraction**, and **Ingestion**.
- You can utilize custom STO scan images and pipelines to run scans as a non-root user. For more details, refer [Configure your pipeline to use STO images from private registry](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/configure-pipeline-to-use-sto-images-from-private-registry.md).
- STO supports three different approaches for loading self-signed certificates. For more information, refer .

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
