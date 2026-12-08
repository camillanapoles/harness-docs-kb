---
title: "fossa-scanner-reference"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/fossa-scanner-reference.md
depth: 6
in_degree: 8
out_degree: 14
images_b64: 1
---
### Fossa step settings for STO scansDirect link to heading(fossa-step-settings-for-sto-scans)

The recommended workflow is to add a Fossa step to a Security Tests or CI Build stage and then configure it as described below.

#### ScanDirect link to heading(scan)

**Scan Mode**
- **Ingestion** Configure the step to [read scan results from a data file](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md) and then ingest, normalize, and deduplicate the data.

**Scan Configuration**

The predefined configuration to use for the scan. All scan steps have at least one configuration.

#### TargetDirect link to heading(target)

**Type**

The target type to scan for vulnerabilities.
- **Repository** Scan a codebase repo.
In most cases, you specify the codebase using a code repo connector that connects to the Git account or repository where your code is stored. For information, go to [Configure codebase](../../../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md).

**Target and Variant Detection**

When **Auto** is enabled for code repositories, the step detects these values using `git`:
- To detect the target, the step runs `git config --get remote.origin.url`.
- To detect the variant, the step runs `git rev-parse --abbrev-ref HEAD`. The default assumption is that the `HEAD` branch is the one you want to scan.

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

The Fossa JSON results file to ingest.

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

### YAML pipeline exampleDirect link to heading(yaml-pipeline-example)

This pipeline pulls a Fossa JSON data file from a GitHub repo and then ingests it.

![][img-1]

| [Previous Fortify on Demand step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/fortify-on-demand-scanner-reference.md) | [Next Gitleaks step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/gitleaks-scanner-reference.md) |

Last updated 1 month ago

Was this helpful?
```
pipeline:
 name: smp-fossa
 identifier: fossastp
 projectIdentifier: STO
 orgIdentifier: default
 tags: {}
 stages:
  - stage:
    name: fossa-test
    identifier: fossatest
    type: SecurityTests
    spec:
     cloneCodebase: false
     execution:
      steps:
       - step:
         type: Run
         name: Pull File
         identifier: Pull_File
         spec:
          connectorRef: CONTAINER_IMAGE_REGISTRY_CONNECTOR
          image: alpine/curl
          shell: Sh
          command: |-
           curl https://github.com/myorg/fossa-scans/latest.json > /harness/latest.json
           cat /harness/latest.json
       - step:
         type: Fossa
         name: Fossa_1
         identifier: Fossa_1
         spec:
          imagePullPolicy: Always
          mode: ingestion
          config: default
          target:
           type: repository
           name: test
           variant: test
          ingestion:
           file: /harness/latest.json
     infrastructure:
      type: KubernetesDirect
      spec:
       connectorRef: K8S_DELEGATE_CONNECTOR
       namespace: harness-delegate-ng
       automountServiceAccountToken: true
       nodeSelector: {}
       os: Linux
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can ingest scan results from [Fossa](https://www.fossa.com/). For a description of the high-level workflow, go to [Run an ingestion scan in an STO Pipeline](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md).

The following topics contain useful information for setting up scanner integrations in STO:
- [What's supported in STO](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/sto-deployments.md)
- [Security Testing Orchestration FAQs](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/faqs.md)
- [Optimize STO pipelines](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/optimize-sto-pipelines.md)

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
