---
title: "reapsaw-scanner-reference"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/reapsaw-scanner-reference.md
depth: 6
in_degree: 11
out_degree: 9
images_b64: 0
---
### Workflow descriptionDirect link to heading(workflow-description)

This workflow applies to scanner integrations that support Ingestion mode.
1. Add a Build or Security stage to your pipeline.
2. Add a Run step and set it up to save your scan results to a shared folder.
For more information, go to [Run an ingestion scan in an STO Pipeline](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md).
3. Add a [Custom Scan](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md) step.
4. Review the for additional requirements and relevant information.
5. Add the relevant `key:value` pairs to **Settings**.

### Custom Scan step settings for Reapsaw scans in STODirect link to heading(custom-scan-step-settings-for-reapsaw-scans-in-sto)

The recommended workflow is to add a Custom Scan step to a Security or Build stage and then configure it as described below.

#### Scanner settingsDirect link to heading(scanner-settings)

These settings are all required.
The scanner name. This is required for all Custom Scan steps.

**Key**

**Value**

The target type to scan.

The [scan mode](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/sto-workflows-overview.md) to use.

Required for most scanner integrations.

#### Target and variantDirect link to heading(target-and-variant)

Every Custom Scan step needs a [target and baseline](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md).
A user-defined label for the code repository, container, application, or configuration to scan. Specify a unique, descriptive name. This makes it much easier to navigate your scan results in the STO UI.

A [user-defined label](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md) for the branch, tag, or other target variant to scan.

#### RepositoryDirect link to heading(repository)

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

| [Previous Qualys Web Application Scanning \(WAS\) step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/qualys-web-app-scanner-reference.md) | [Next ScoutSuite step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/scoutsuite-scanner-reference.md) |

Last updated 1 month ago

Was this helpful?
```
product_name
```
```
reapsaw
```
```
scan_type
```
```
repository
```
```
policy_type
```
```
ingestionOnly
```
```
product_config_name
```
```
default
```
```
target_name
```
```
target_variant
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

You can ingest scan results for your code repositories from [Reapsaw](https://github.com/dowjones/reapsaw/wiki).