---
title: "useDefault will extend the base configuration with the default gitleaks config: <a href=\"#usedefault-will-extend-the-base-configuration-with-the-default-gitleaks-config\" id=\"usedefault-will-extend-the-base-configuration-with-the-default-gitleaks-config\"></a>"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/gitleaks-scanner-reference.md
depth: 6
in_degree: 9
out_degree: 16
images_b64: 2
---
# useDefault will extend the base configuration with the default gitleaks config: <a href="#usedefault-will-extend-the-base-configuration-with-the-default-gitleaks-config" id="usedefault-will-extend-the-base-configuration-with-the-default-gitleaks-config"></a>
# https://github.com/zricethezav/gitleaks/blob/master/config/gitleaks.toml <a href="#httpsgithubcomzricethezavgitleaksblobmasterconfiggitleakstoml" id="httpsgithubcomzricethezavgitleaksblobmasterconfiggitleakstoml"></a>
useDefault = true

[allowlist]
# Recommended practice is to add your secrets to a regexes array, <a href="#recommended-practice-is-to-add-your-secrets-to-a-regexes-array" id="recommended-practice-is-to-add-your-secrets-to-a-regexes-array"></a>
# not to a commits array. <a href="#not-to-a-commits-array" id="not-to-a-commits-array"></a>
regexTarget = "match"
description = "whitelist public and test secrets"
regexes = [
'''1234567890abcdef1234567890abcdef''',
'''abcdef1234567890abcdef1234567890''',
]
```bash
#### Redact secretsDirect link to heading(redact-secrets)

Harness recommends that you configure the Gitleaks step to .

#### Speed up your scansDirect link to heading(speed-up-your-scans)

To speed up your scan times, you can configure the Gitleaks step to . By default, Gitleaks scans the entire commit history.

#### Write custom detection rulesDirect link to heading(write-custom-detection-rules)

You can also write your own [custom detection rules](https://github.com/gitleaks/gitleaks?tab=readme-ov-file#configuration).
- For examples, go to the [default Gitleaks config](https://github.com/zricethezav/gitleaks/blob/master/config/gitleaks.toml).
- If you want to contribute to the default configuration, go to the [Contributing guidelines](https://github.com/zricethezav/gitleaks/blob/master/README.md).
- For information about advanced configurations, go to [Stop leaking secrets - configuration](https://blog.gitleaks.io/stop-leaking-secrets-configuration-2-3-aeed293b1fbf).

#### For more informationDirect link to heading(for-more-information)

The following topics contain useful information for setting up scanner integrations in STO:
- [What's supported in STO](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/sto-deployments.md)
- [Security Testing Orchestration FAQs](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/faqs.md)
- [Optimize STO pipelines](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/optimize-sto-pipelines.md)

### Gitleaks step settings for STO scansDirect link to heading(gitleaks-step-settings-for-sto-scans)

The recommended workflow is to add a GitLeaks step to a Security or Build stage and then configure it as described below.

#### Scan ModeDirect link to heading(scan-mode)
- **Ingestion** Configure the step to [read scan results from a data file](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md) and then ingest, normalize, and deduplicate the data.
- **Orchestration** Configure the step to [run a scan](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/run-an-orchestrated-scan-in-sto.md) and then ingest, normalize, and deduplicate the results.

#### Scan ConfigurationDirect link to heading(scan-configuration)

The predefined configuration to use for the scan. All scan steps have at least one configuration.

#### TargetDirect link to heading(target)

**Type**
- **Repository** Scan a codebase repo.
 In most cases, you specify the codebase using a code repo connector that connects to the Git account or repository where your code is stored. For information, go to [Configure codebase](../../../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md).

**Target and variant detection**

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

Use this field to run the [`gitleaks`](https://github.com/gitleaks/gitleaks) scanner with additional CLI flags such as:

`--redact --log-opts="-n 1000"`
- `--redact` redacts secrets in the log output.
- `--log-opts` narrows the range of commits that Gitleaks scans in a Pull Request. For example, `-n 1000` limits the scan to the last 1000 commits. You can also scan a range of commits using a command such as: `tool_args : --log-opts=="--all commitA..commitF"`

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

You can also use this field to .

#### Additional ConfigurationDirect link to heading(additional-configuration)

The fields under **Additional Configuration** vary based on the type of infrastructure. Depending on the infrastructure type selected, some fields may or may not appear in your settings. Below are the details for each field
- Override Security Test Image
#### Advanced settingsDirect link to heading(advanced-settings)

In the **Advanced** settings, you can use the following options:
- [Conditional Execution](../../../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md)
- [Failure Strategy](../../../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)
- [Looping Strategy](../../../../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md)
- [Policy Enforcement](../../../../../../harness-platform/use-harness-platform/governance/policy-as-code/harness-governance-overview.md)

### Configure GitLeaks as a Built-in ScannerDirect link to heading(configure-gitleaks-as-a-built-in-scanner)

The GitLeaks scanner is available as a [built-in scanner](../../../../../../security-testing-orchestration/~/changes/5/use-sto/set-up-sto-scans/built-in-scanners.md) in STO. Configuring it as a built-in scanner enables the step to automatically perform scans using the free version without requiring any licenses. Follow these steps to set it up:
1. Search for **Secret Detection** in the step palette or navigate to the **Built-in Scanners** section and select the **Secret Detection** step.
2. Expand the **Additional CLI Flags** section if you want to configure optional CLI flags.
3. Click **Add Scanner** to save the configuration.

The scanner will automatically use the free version, detect scan targets, and can be further configured by clicking on the step whenever needed.

### Proxy settingsDirect link to heading(proxy-settings)

This step supports private network connectivity if you're using Harness Cloud infrastructure. For information on connectivity options, see [IP allowlisting](../../../../../../harness-platform/use-harness-platform/references/network-and-security/ip-allowlisting.md). When using proxy configurations, the `HTTPS_PROXY` and `HTTP_PROXY` variables are automatically set to route traffic through the secure tunnel. If there are specific addresses that you want to bypass the proxy, you can define those in the `NO_PROXY` variable. This can be configured in the **Settings** of your step.

If you need to configure a different proxy, you can manually set the `HTTPS_PROXY`, `HTTP_PROXY`, and `NO_PROXY` variables in the **Settings** of your step.

**Definitions of Proxy variables:**
- `HTTPS_PROXY`: Specify the proxy server for HTTPS requests, example `https://sc.internal.harness.io`
- `HTTP_PROXY`: Specify the proxy server for HTTP requests, example `http://sc.internal.harness.io`
- `NO_PROXY`: Specify the domains as comma-separated values that should bypass the proxy. This allows you to exclude certain traffic from being routed through the proxy.

### Gitleaks step configuration example for STODirect link to heading(gitleaks-step-configuration-example-for-sto)

Here's an example of a configured Gitleaks step.

### Gitleaks ingestion pipeline example for STODirect link to heading(gitleaks-ingestion-pipeline-example-for-sto)

The following pipeline shows an end-to-end ingestion workflow. The pipeline consists of a Build stage with two steps:
1. A Run step that sends a `gitleaks detect` command to the local Gitleaks container to scan the [codebase](../../../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md) specified for the pipeline. This command specifies the output file for the scan results: `/shared/scan_results/sarif_simple.sarif`.
2. A Gitleaks step that auto-detects the data file type \(SARIF\) and then ingests and normalizes the data from the output file.

![][img-1]

### Gitleaks orchestration pipeline example for STODirect link to heading(gitleaks-orchestration-pipeline-example-for-sto)

The following pipeline illustrates an orchestration workflow where the Gitleaks step scans the codebase and ingests the results in one step.

![][img-2]

| [Previous Fossa step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/fossa-scanner-reference.md) | [Next GitHub Advanced Security step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/github-advanced-security.md) |

Last updated 1 month ago

Was this helpful?
```
  - stage:
spec:
sharedPaths:
     - /shared/scan_results
```
```
- step:
type: Gitleaks
name: gitleaks
identifier: gitleaks
spec:
mode: ingestion
config: default
target:
name: nodegoat
type: repository
variant: dev
advanced:
log:
level: debug
ingestion:
file: /path/of/file.sarif
description: gitleaks step
```
```bash
pipeline:
projectIdentifier: STO
orgIdentifier: default
tags: {}
stages:
  - stage:
name: gitleaks-build-stage
identifier: gitleaksbuildstage
type: CI
spec:
cloneCodebase: true
execution:
steps:
       - stepGroup:
name: Ingestion Workflow with a runs step
identifier: Generation
steps:
          - step:
type: Run
name: gitleaks
identifier: Run_1
spec:
connectorRef: CONTAINER_IMAGE_REGISTRY_CONNECTOR
image: zricethezav/gitleaks:latest
shell: Sh
command: |
gitleaks detect --source /harness --report-path /shared/scan_results/ingest-data.sarif --report-format 'sarif' --exit-code 0 --redact -v
resources:
limits:
memory: 2048Mi
cpu: 2000m
when:
stageStatus: Success
          - step:
type: Gitleaks
name: gitleaks_ingest
identifier: gitleaks_ingest
spec:
mode: ingestion
config: default
target:
name: gitleaks-example
type: repository
variant: master
advanced:
log:
level: info
ingestion:
file: /shared/scan_results/ingest-data.sarif
sharedPaths:
      - /shared/scan_results
caching:
enabled: false
paths: []
infrastructure:
type: KubernetesDirect
spec:
connectorRef: K8S_DELEGATE_CONNECTOR
namespace: harness-delegate-ng
automountServiceAccountToken: true
nodeSelector: {}
os: Linux
properties:
ci:
codebase:
connectorRef: CODEBASE_CONNECTOR
repoName: dvpwa
build: <+input>
identifier: Gitleaks_docsexample_INGESTION
name: Gitleaks_docsexample_INGESTION
```
```
pipeline:
projectIdentifier: STO
orgIdentifier: default
tags: {}
stages:
  - stage:
name: gitleaks-build-stage
identifier: gitleaksbuildstage
type: CI
spec:
cloneCodebase: true
execution:
steps:
       - stepGroup:
name: "STO Orchestration "
identifier: Orchestration
steps:
          - step:
type: Gitleaks
name: gitleaks_orch
identifier: gitleaks_orch
spec:
mode: orchestration
config: default
target:
name: gitleaks-example
type: repository
variant: master
advanced:
log:
level: info
settings:
tool_args: "--log-opts=\"-n 1000\"`"
resources:
limits:
memory: 2048Mi
cpu: 2000m
sharedPaths:
      - /shared/scan_results
caching:
enabled: false
paths: []
infrastructure:
type: KubernetesDirect
spec:
connectorRef: K8S_DELEGATE_CONNECTOR
namespace: harness-delegate-ng
automountServiceAccountToken: true
nodeSelector: \{}
os: Linux
properties:
ci:
codebase:
connectorRef: CODEBASE_CONNECTOR
repoName: dvpwa
build: <+input>
identifier: gitleaks_docs_example_ORCHESTRATION
name: gitleaks_docs_example_ORCHESTRATION
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can scan your code repositories using [Gitleaks](https://github.com/gitleaks) and ingest your results into Harness STO.

### Important notesDirect link to heading(important-notes)

This section describes recommended best practices and references to useful information.

#### Update your allowlist with inactive secretsDirect link to heading(update-your-allowlist-with-inactive-secrets)

You can specify an allowlist of secrets that are inactive, rotated, deactivated, or false positives. Gitleaks ignores these secrets during a scan. Set up your allowlist in a [.gitleaks.toml file](https://github.com/gitleaks/gitleaks/blob/master/config/gitleaks.toml) and place it at the root of your repository.

It is best practice to update your allowlist with secrets that are inactive, rotated, deactivated, or false positives. Otherwise, Gitleaks will continue to detect these secrets in your commit history even after they have been updated in your code.

The following steps outline the recommended workflow:
1. Run a Gitleaks scan and review the detected passwords, tokens, and other secrets.
2. Rotate or deactivate all secrets that are currently active.
3. Compile a list of all secrets that are now inactive, rotated, deactivated, or false positives.
4. Update the allowlist in `.gitleaks.toml` to include these secrets.

Harness recommends that you add your secrets as plain text to the `regexes` array, as shown in this example. This is the most reliable method to ensure that Gitleaks detects only active secrets when you run another scan.

.gitleaks.toml example

```
title = "example gitleaks config"

[extend]

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
[img-2]: data:image/png;base64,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
