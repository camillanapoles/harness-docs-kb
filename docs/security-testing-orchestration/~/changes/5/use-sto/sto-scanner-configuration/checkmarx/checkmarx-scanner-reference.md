---
title: "checkmarx-scanner-reference"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/checkmarx/checkmarx-scanner-reference.md
depth: 7
in_degree: 13
out_degree: 16
images_b64: 0
---
### Checkmarx step settingsDirect link to heading(checkmarx-step-settings)

The recommended workflow is to add a Checkmarx step to a **Security** or **Build** stage and then configure it as described below.

#### ScanDirect link to heading(scan)

**Scan Mode**
- **Orchestration mode**: In this mode, the step executes the scan, then processes the results by normalizing and deduplicating them.
- **Ingestion mode**: In this mode, the Checkmarx step reads scan results from a data file, normalizes the data, and removes duplicates. It supports ingestion of results from any Checkmarx scanner that produces output in the [SARIF format](https://docs.oasis-open.org/sarif/sarif/v2.0/sarif-v2.0.md).
- **Extraction mode**: In this mode, the Checkmarx step retrieves scan results from the Checkmarx portal and stores them in STO. This mode is supported only for Checkmarx SAST \(CxSAST\).

**Scan Configuration**

The predefined configuration to use for the scan. All scan steps have at least one configuration.
- **SAST** or **Default** - Checkmarx Static Application Security Testing. Checkmarx step runs a SAST scan using the [CxConsole CLI](https://checkmarx.com/resource/documents/en/34965-8152-running-scans-from-the-cli.md)
- **CxSCA** - Checkmarx Software Composition Analysis
- **CxOSA** - Checkmarx Open Source Analysis

#### TargetDirect link to heading(target)

**Type**
- **Repository** Scan a codebase repo.
In most cases, you specify the codebase using a code repo connector that connects to the Git account or repository where your code is stored. For information, go to [Configure codebase](../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md).

**Target and variant detection**

When **Auto** is enabled for code repositories, the step detects these values using `git`:
- To detect the target, the step runs `git config --get remote.origin.url`.
- To detect the variant, the step runs `git rev-parse --abbrev-ref HEAD`. The default assumption is that the `HEAD` branch is the one you want to scan.

Note the following:
- **Auto** is not available when the **Scan Mode** is **Ingestion**.
- By default, **Auto** is selected when you add the step. You can change this setting if needed.

**Name**

The identifier for the [target](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md), such as `codebaseAlpha` or `jsmith/myalphaservice`. Descriptive target names make it much easier to navigate your scan data in the STO UI.

It is good practice to for every target.

**Variant**

The identifier for the specific variant to scan. This is usually the branch name, image tag, or product version. Harness maintains a historical trend for each variant.

**Workspace**

The workspace path on the pod running the scan step. The workspace path is `/harness` by default.

You can override this if you want to scan only a subset of the workspace. For example, suppose the pipeline publishes artifacts to a subfolder `/tmp/artifacts` and you want to scan these artifacts only. In this case, you can specify the workspace path as `/harness/tmp/artifacts`.

Additionally, you can specify individual files to scan as well. For instance, if you only want to scan a specific file like `/tmp/iac/infra.tf`, you can specify the workspace path as `/harness/tmp/iac/infra.tf`

#### Ingestion fileDirect link to heading(ingestion-file)

The path to your scan results when running an [Ingestion scan](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md), for example `/shared/scan_results/myscan.latest.sarif`.
- The data file must be in a for the scanner.
- The data file must be accessible to the scan step. It's good practice to save your results files to a in your stage. In the visual editor, go to the stage where you're running the scan. Then go to **Overview** > **Shared Paths**. You can also add the path to the YAML stage definition like this:

#### AuthenticationDirect link to heading(authentication)

**Domain**

The fully-qualified URL to the scanner.
- For **Default** and **CxOSA** scan configurations, the domain URL must end with the `/cxrestapi` route.
- For **CxSCA** scan configuration, the domain should be set to `sca.checkmarx.net`.

**Enforce SSL**

The step and the scanner communicate over SSL by default. Set this to **false** to disable SSL \(not safe\).

**Access ID**

The username to log in to the scanner.

**Access Token**

The access token to log in to the scanner. This is usually a password or an API key.

You should create a Harness text secret with your encrypted token and reference the secret using the format `<+secrets.getValue("my-access-token")>`. For more information, go to [Add and Reference Text Secrets](../../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md).

#### Scan toolDirect link to heading(scan-tool)

**Team Name**

The Checkmarx team name. Use the format `/<``server-name``>/<``team-name``>`, for example, `/server1.myorg.org/devOpsEast`. In some cases, your Checkmarx's Account or tenant name may be used as the Team Name.

**Project Name**

The name of the scan project as defined in the scanner. This is the also the target name in the Harness UI \(Security Tests > Test Targets\).

If the specified project does not exist, the step will create a new project using the provided Project Name.

**Use Raw Scanner Severity**

This option allows you to configure the step to use the severity reported directly by the scanner. By default, STO assigns severity based on numeric scores \(such as CVSS\). When this option is enabled, STO bypasses its internal severity mapping and uses the severity levels reported by the scanner \(e.g., Critical, High, Medium, Low\).

To enable this behavior, check the **Use Raw Scanner Severity** field \(recommended\), or add `ingest_tool_severity: true` setting in the **Settings** section.

#### Log levelDirect link to heading(log-level)

The minimum severity of the messages you want to include in your scan logs. You can specify one of the following:
- **DEBUG**
- **INFO**
- **WARNING**
- **ERROR**

#### Additional CLI flagsDirect link to heading(additional-cli-flags)

Use this field to run the [Checkmarx plugin](https://checkmarx.com/resource/documents/en/34965-8152-running-scans-from-the-cli.md) with flags such as:
- `-incremental`: Run an .
- `-LocationPathExclude`: Exclude one or more paths from the scan.
- `-LocationFilesExclude`: Exclude one or more paths from the scan.
- `-OsaPathExclude`: Exclude matching paths from the scan.
- `-OsaFilesExclude`: Exclude matching files from the scan.
- `-C or -Comment`: Add a comment to the scan. This is useful for attaching metadata. When specified, the value is added under Issue Raw Details in the Issue Details view as a `CLI Comment`.

Passing additional CLI flags is an advanced feature. Harness recommends the following best practices:
- Test your flags and arguments thoroughly before you use them in your Harness pipelines. Some flags might not work in the context of STO.
- Don't add flags that are already used in the default configuration of the scan step.
To check the default configuration, go to a pipeline execution where the scan step ran with no additional flags. Check the log output for the scan step. You should see a line like this:
`Command [ scancmd -f json -o /tmp/output.json ]`
In this case, don't add `-f` or `-o` to **Additional CLI flags**.

#### Incremental scansDirect link to heading(running-incremental-scans-with-checkmarx)

In some cases, you might want to run an incremental rather than a full scan with Checkmarx due to time or licensing limits. An incremental scan evaluates only new or changed code in a merge or pull request. Incremental scans are faster than full scans, but become less accurate over time.

Consider carefully when to run incremental vs. full scans. Go to [When should I use Incremental Scans vs Full Scans in CxSAST?](https://support.checkmarx.com/s/article/When-should-I-use-an) in the Checkmarx documentation to decide which scan type fits.

**Fail on Severity**

Every STO scan step has a **Fail on Severity** setting. If the scan finds any vulnerability with the specified [severity level](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/severities.md) or higher, the pipeline fails automatically. You can specify one of the following:
- `CRITICAL`
- `HIGH`
- `MEDIUM`
- `LOW`
- `INFO`
- `NONE` — Do not fail on severity

The YAML definition looks like this: `fail_on_severity : critical # | high | medium | low | info | none`

#### Exclude issues flagged as not exploitableDirect link to heading(exclude-issues-marked-as-not-exploited)

You can configure the Checkmarx ingestion step to exclude issues detected by Checkmarx but flagged as Not Exploitable. To enable this setting, add the following key-value pair under **Settings**:

`hide_not_exploitable` : `True`

#### Additional configurationDirect link to heading(additional-configuration)

The fields under **Additional Configuration** vary based on the type of infrastructure. Depending on the infrastructure type selected, some fields may or may not appear in your settings. Below are the details for each field
- Override Security Test Image
#### Advanced settingsDirect link to heading(advanced-settings)

In the **Advanced** settings, you can use the following options:
- [Conditional Execution](../../../../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md)
- [Failure Strategy](../../../../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)
- [Looping Strategy](../../../../../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md)
- [Policy Enforcement](../../../../../../../harness-platform/use-harness-platform/governance/policy-as-code/harness-governance-overview.md)

### Proxy settingsDirect link to heading(proxy-settings)

This step supports private network connectivity if you're using Harness Cloud infrastructure. For information on connectivity options, see [IP allowlisting](../../../../../../../harness-platform/use-harness-platform/references/network-and-security/ip-allowlisting.md). When using proxy configurations, the `HTTPS_PROXY` and `HTTP_PROXY` variables are automatically set to route traffic through the secure tunnel. If there are specific addresses that you want to bypass the proxy, you can define those in the `NO_PROXY` variable. This can be configured in the **Settings** of your step.

If you need to configure a different proxy, you can manually set the `HTTPS_PROXY`, `HTTP_PROXY`, and `NO_PROXY` variables in the **Settings** of your step.

**Definitions of Proxy variables:**
- `HTTPS_PROXY`: Specify the proxy server for HTTPS requests, example `https://sc.internal.harness.io`
- `HTTP_PROXY`: Specify the proxy server for HTTP requests, example `http://sc.internal.harness.io`
- `NO_PROXY`: Specify the domains as comma-separated values that should bypass the proxy. This allows you to exclude certain traffic from being routed through the proxy.

### TroubleshootingDirect link to heading(troubleshooting)

If something goes wrong, these pages cover the most likely causes:
- Go to [Optimize STO pipelines](../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/optimize-sto-pipelines.md) to fix scans that fail or slow down because of resource limits.
- Go to [Security Testing Orchestration \(STO\) FAQs](../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/faqs.md) to resolve other common scan problems.

### Next stepsDirect link to heading(next-steps)
- Go to [Run an Orchestration scan in an STO Pipeline](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/run-an-orchestrated-scan-in-sto.md) to understand how orchestration mode works.
- Go to [Run an ingestion scan in an STO Pipeline](../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md) to understand how ingestion mode works.

| [Previous Checkmarx](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/checkmarx.md) | [Next Checkmarx One step configuration](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/checkmarx/checkmarxone-scanner-reference.md) |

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

The Checkmarx step in Harness STO enables you to scan your code for security vulnerabilities, you can perform Checkmarx **CxSAST**, **CxSCA**, and **CxOSA** scanning in , and modes of STO. This document will guide you through understanding the fields, configuring them, and providing any necessary information for setting up the step.
- You can utilize custom STO scan images and pipelines to run scans as a non-root user. Go to [Configure your pipeline to use STO images from private registry](../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/configure-pipeline-to-use-sto-images-from-private-registry.md) to set this up.
- STO supports three different approaches for loading self-signed certificates. Go to to choose an approach.