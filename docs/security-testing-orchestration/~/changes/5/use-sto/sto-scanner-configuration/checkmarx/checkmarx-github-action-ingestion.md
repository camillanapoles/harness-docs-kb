---
title: "checkmarx-github-action-ingestion"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/checkmarx/checkmarx-github-action-ingestion.md
depth: 7
in_degree: 4
out_degree: 4
images_b64: 0
---
#### Pipeline stepsDirect link to heading(pipeline-steps)
1. [**GitHub Actions Plugin**](../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/use-drone-plugins/run-a-git-hub-action-in-cie.md): Executes the [Checkmarx CxFlow GitHub Action](https://github.com/checkmarx-ts/checkmarx-cxflow-github-action) to perform the scan.
2. [**Checkmarx Step**](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/checkmarx/checkmarx-scanner-reference.md): Ingests the scan results from the GitHub Actions Plugin step and feeds them into STO.

#### Shared path configurationDirect link to heading(shared-path-configuration)

Since this process involves ingestion, configure a shared path in the **Overview** section of your stage:
1. Navigate to **Overview** of your stage.
2. Under **Shared Path**, add `/shared/scan_results/`.

This directory will store the **SARIF** scan results from the GitHub Action, which the Checkmarx step will use for ingestion.

#### Configure GitHub Actions PluginDirect link to heading(configure-github-actions-plugin)
1. Add the **GitHub Actions Plugin** to the **Security** or **Build** stage of your pipeline.
2. Set the **Uses** field to `checkmarx-ts/checkmarx-cxflow-github-action@v1.6`.
3. Configure key-value pairs under **Settings** to define scan parameters.
  - project: ProjectName
  - team: /Server/team/name
  - scanners: sca
  - checkmarx\_url: `<+secrets.getValue("my-checkmarx-url")>`
  - checkmarx\_username: username
  - checkmarx\_password: `<+secrets.getValue("my-checkmarx-password")>`
  - checkmarx\_client\_secret: `<+secrets.getValue("my-checkmarx-client-secret")>`
  - sca\_username: username
  - sca\_password: `<+secrets.getValue("my-sca-password")>`
  - sca\_tenant: cxintegrations
  - break\_build: false

For a complete list of supported input parameters, refer to the [CxFlow GitHub Action documentation](https://github.com/checkmarx-ts/checkmarx-cxflow-github-action?tab=readme-ov-file#inputs).

#### Configure Checkmarx step for ingestionDirect link to heading(configure-checkmarx-step-for-ingestion)
1. Add the **Checkmarx** step to the pipeline.
2. Set **Scan Mode** to **Ingestion**.
3. Set **Scan Configuration** to **Default**.
4. Configure **Name and Variant** as per the .
5. Set **Ingestion File** to the path of the SARIF scan results file stored in `/shared/scan_results/`.

For additional configurations, refer to the .

#### Sample pipeline YAMLDirect link to heading(sample-pipeline-yaml)

Here’s the sample pipeline YAML, which you can copy and use

| [Previous Checkmarx One step configuration](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/checkmarx/checkmarxone-scanner-reference.md) | [Next Checkov IaC scanning](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/checkov-iac-scan.md) |

Last updated 1 month ago

Was this helpful?
```perl
pipeline:
name: cx Ingest via docs
identifier: cx_Ingest_via_docs
projectIdentifier: Exploratory
orgIdentifier: SSCA
tags: {}
properties:
  ci:
  codebase:
    connectorRef: GITHUB_CONNECTOR
    repoName: https://github.com/OWASP/NodeGoat
    build: <+input>
stages:
  - stage:
    name: CheckmarxSCA
    identifier: checkmarxone
    type: CI
    spec:
    cloneCodebase: true
    execution:
      steps:
      - step:
        type: Action
        name: Checkmarx Scan GHA
        identifier: CxFlow
        spec:
          uses: checkmarx-ts/checkmarx-cxflow-github-action@v1.6
          with:
          project: SampleProject
          team: /CxServer/nzsouth
          scanners: sca
          checkmarx_url: <+secrets.getValue("my-checkmarx-url")>
          checkmarx_username: zeronorth
          checkmarx_password: <+secrets.getValue("my-checkmarx-password")>
          checkmarx_client_secret: <+secrets.getValue("my-checkmarx-client-secret")>
          sca_username: harness
          sca_password: <+secrets.getValue("my-sca-passeword")>
          sca_tenant: cxIntegrations
          break_build: false
      - step:
        type: Checkmarx
        name: ingest-cmarx
        identifier: Checkmarx_1
        spec:
          mode: ingestion
          config: default
          target:
          type: repository
          name: <+pipeline.name>
          variant: dev
          advanced:
          log:
            level: debug
          runAsUser: "1001"
          ingestion:
          file: /shared/scan_results/
    platform:
      os: Linux
      arch: Amd64
    runtime:
      type: Cloud
      spec: {}
    sharedPaths:
      - /shared/scan_results/
    identifier: CheckmarxGitAction
    name: CheckmarxGitAction
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can use the [Checkmarx CxFlow GitHub Action](https://github.com/checkmarx-ts/checkmarx-cxflow-github-action) with Harness to perform security scans and ingest the scan results into Harness STO. This document details how to configure your pipeline to run the **Checkmarx CxFlow GitHub Action** for scanning and ingest the results using the [Checkmarx step](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/checkmarx/checkmarx-scanner-reference.md) in STO.