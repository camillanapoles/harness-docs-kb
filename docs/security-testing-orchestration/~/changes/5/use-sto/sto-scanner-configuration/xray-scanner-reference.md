---
title: "xray-scanner-reference"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/xray-scanner-reference.md
depth: 6
in_degree: 11
out_degree: 8
images_b64: 0
---
### Workflow descriptionsDirect link to heading(workflow-descriptions)

This workflow applies to scanner integrations that support Ingestion mode.
1. Add a Build or Security stage to your pipeline.
2. Add a Run step and set it up to save your scan results to a shared folder.
For more information, go to [Run an ingestion scan in an STO Pipeline](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md).
3. Add a [Custom Scan](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md) step.
4. Review the for additional requirements and relevant information.
5. Add the relevant `key:value` pairs to **Settings**.

**Required settings**
YAML step example

### Custom Scan step settings for JFrog XRayDirect link to heading(custom-scan-step-settings-for-jfrog-xray)

#### Scanner settingsDirect link to heading(scanner-settings)

These settings are required.

**Key**

**Value**

**Product config**

#### Target and variantDirect link to heading(target-and-variant)

Every Custom Scan step needs a [target and baseline](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md).
A user-defined label for the code repository, container, application, or configuration to scan. Specify a unique, descriptive name. This makes it much easier to navigate your scan results in the STO UI.

A [user-defined label](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/targets-and-baselines.md) for the branch, tag, or other target variant to scan.

#### Ingestion fileDirect link to heading(ingestion-file)

This setting applies to Custom Scan steps when the `policy_type` is [`ingestionOnly`](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md).

The path to your scan results when running an [Ingestion scan](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md), for example `/shared/scan_results/myscan.latest.sarif`.
- The data file must be in a for the scanner.
- The data file must be accessible to the scan step. It's good practice to save your scan results to a in your stage. In the visual editor, go to the stage where you're running the scan. Then go to **Overview** > **Shared Paths**. You can also add the path to the YAML stage definition like this:

#### Fail on severityDirect link to heading(fail-on-severity)

If the scan finds any vulnerability with the specified [severity level](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/severities.md) or higher, the pipeline fails automatically. `NONE` means do not fail on severity.

For more information, go to:
- [STO workflows for blocking builds and PRs](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/stop-builds-based-on-scan-results/stop-pipelines-overview.md).
- [Exemptions to override Fail on Severity thresholds for specific issues in STO](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-exempt-issues/exemption-workflows.md)

### YAML pipeline exampleDirect link to heading(yaml-pipeline-example)

The following pipeline example shows a simple ingestion workflow. The Run step downloads a results file to `/shared/scan_results/xray2.json`. The Custom Scan step then ingests the file.

For information about running scans using XRay, go to the JFrog documentation.

| [Previous Wiz IaC scanning](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/wiz/iac-scans-with-wiz.md) | [Next Zed Attack Proxy \(ZAP\)](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/zap.md) |

Last updated 1 month ago

Was this helpful?
```
- step:
  type: Security
  name: custom_scan_xray
  identifier: custom_scan_xray
  spec:
   privileged: true
   settings:
    policy_type: ingestionOnly
    scan_type: containerImage
    product_name: xray
    product_config_name: default
    target_name: YOUR_REPO/YOUR_IMAGE
    target_variant: YOUR_TAG
    ingestion_file: /shared/scan_results/xray2.json
```
```
product_name
```
```
xray
```
```
scan_type
```
```
containerImage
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
```bash
pipeline:
 name: xray_ingest_example
 identifier: xray_ingest_example
 projectIdentifier: default
 orgIdentifier: default
 tags: {}
 properties:
  ci:
   codebase:
    connectorRef: stoplugins
    build: <+input>
 stages:
  - stage:
    name: xray_scan_stage
    identifier: xray_scan_stage
    description: ""
    type: SecurityTests
    spec:
     cloneCodebase: true
     caching:
      enabled: true
      paths: []
     platform:
      os: Linux
      arch: Amd64
     runtime:
      type: Cloud
      spec: {}
     execution:
      steps:
       - step:
         type: Run
         name: pull_from_s3
         identifier: pull_from_s3
         spec:
          connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR_ID
          image: amazon/aws-cli
          shell: Sh
          command: aws s3api get-object --bucket my-xray-scan-results --key YOUR_RESULTS_FILE /shared/scan_results/YOUR_RESULTS_FILE
          envVariables:
           AWS_ACCESS_KEY_ID: <+secrets.getValue("YOUR_AWS_ACCESS_KEY")>
           AWS_SECRET_ACCESS_KEY: <+secrets.getValue("YOUR_SECRET_ACCESS_KEY")>
           AWS_DEFAULT_REGION: us-east-1
         when:
          stageStatus: Success
       - step:
         type: Security
         name: custom_scan_xray
         identifier: custom_scan_xray
         spec:
          privileged: true
          settings:
           policy_type: ingestionOnly
           scan_type: containerImage
           product_name: xray
           product_config_name: default
           target_name: YOUR_REPO/YOUR_IMAGE
           target_variant: YOUR_TAG
           ingestion_file: /shared/scan_results/YOUR_RESULTS_FILE
     sharedPaths:
      - /shared/scan_results/
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can ingest scan results for your container images from [JFrog Xray](https://jfrog.com/help/r/jfrog-security-documentation).