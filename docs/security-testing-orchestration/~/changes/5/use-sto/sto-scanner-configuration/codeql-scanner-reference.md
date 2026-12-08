---
title: "codeql-scanner-reference"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/codeql-scanner-reference.md
depth: 6
in_degree: 7
out_degree: 15
images_b64: 1
---
### Important notes for running CodeQL scans in STODirect link to heading(important-notes-for-running-codeql-scans-in-sto)

#### Root access requirementsDirect link to heading(root-access-requirements)

If you want to add trusted certificates to your scan images at runtime, you need to run the scan step with root access.

You can utilize custom STO scan images and pipelines to run scans as a non-root user. For more details, refer [Configure your pipeline to use STO images from private registry](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/configure-pipeline-to-use-sto-images-from-private-registry.md).

#### For more informationDirect link to heading(for-more-information)

The following topics contain useful information for setting up scanner integrations in STO:
- [What's supported in STO](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/sto-deployments.md)
- [Security Testing Orchestration FAQs](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/faqs.md)
- [Optimize STO pipelines](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/optimize-sto-pipelines.md)

### CodeQL step settings for STO scansDirect link to heading(codeql-step-settings-for-sto-scans)

The recommended workflow is to add a CodeQL step to a Security or Build stage and then configure it as described below.

#### ScanDirect link to heading(scan)

#### Scan modeDirect link to heading(scan-mode)
- **Ingestion** Configure the step to [read scan results from a data file](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md) and then ingest, normalize, and deduplicate the data.

**Scan configuration**

The predefined configuration to use for the scan. All scan steps have at least one configuration.

#### TargetDirect link to heading(target)

**Type**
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

#### Ingestion fileDirect link to heading(ingestion-file)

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

Use this field to run the [CodeQL scanner binary](https://codeql.github.com/docs/) with additional flags.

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
#### Advanced settingsDirect link to heading(advanced-settings)

In the **Advanced** settings, you can use the following options:
- [Conditional Execution](../../../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md)
- [Failure Strategy](../../../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)
- [Looping Strategy](../../../../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md)
- [Policy Enforcement](../../../../../../harness-platform/use-harness-platform/governance/policy-as-code/harness-governance-overview.md)

### CodeQL pipeline exampleDirect link to heading(codeql-pipeline-example)

The following pipeline illustrates a simple ingestion scan. It consists of two steps. A Run step generates an example CodeQL data file in SARIF format. A CodeQL step then ingests the data.

![][img-1]

| [Previous Cortex Cloud step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/cortex-cloud-scanner-reference.md) | [Next Coverity step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/coverity-scanner-reference.md) |

Last updated 1 month ago

Was this helpful?
```
  - stage:
   spec:
    sharedPaths:
     - /shared/scan_results
```
```php
pipeline:
 projectIdentifier: STO
 orgIdentifier: default
 tags: {}
 stages:
  - stage:
    name: ingestion
    identifier: ingestion
    type: SecurityTests
    spec:
     cloneCodebase: false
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
         type: Run
         name: create codeql sarif
         identifier: create_codeql_sarif
         spec:
          connectorRef: CONTAINER_IMAGE_REGISTRY_CONNECTOR
          image: alpine
          shell: Sh
          command: |-
           pwd
           echo '{
             "$schema": "",
             "version": "sarif-2.1.0",
             "runs": [
              {
               "tool": {
                "driver": {
                 "name": "CodeQL",
                 "version": "2.5.7",
                 "semanticVersion": "2.5.7+1234567890",
                 "informationUri": "https://github.com/github/codeql",
                 "properties": {
                  "analysisTarget": "myproject",
                  "analysisTimestamp": "2023-04-03T14:00:00Z",
                  "analysisDuration": 120000,
                  "query": "detect-external-libs.ql",
                  "queryUrl": "https://github.com/github/codeql/blob/master/javascript/ql/src/semmle/javascript/Security/CWE/CWE-094/ExternalLibraries.ql"
                 }
                }
               },
               "results": [
                {
                 "ruleId": "js/detect-external-libs",
                 "message": {
                  "text": "The following external libraries were found: jQuery, Lodash"
                 },
                 "locations": [
                  {
                   "physicalLocation": {
                    "artifactLocation": {
                     "uri": "/path/to/myproject/js/script.js"
                    },
                    "region": {
                     "startLine": 10,
                     "startColumn": 1,
                     "endLine": 10,
                     "endColumn": 15
                    }
                   }
                  }
                 ],
                 "level": "warning",
                 "properties": {
                  "severity": "high",
                  "confidence": "medium"
                 }
                }
               ]
              }
             ]
            }'> codeql.sarif
           ls
       - step:
         type: CodeQL
         name: CodeQL_1
         identifier: CodeQL_1
         spec:
          mode: ingestion
          config: default
          target:
           name: login_microservice
           type: repository
           variant: my_hotfix_branch
          advanced:
           log:
            level: info
           fail_on_severity: critical
          ingestion:
           file: /harness/codeql.sarif
     sharedPaths:
      - /var/run
      - /shared/scan_results/
 identifier: codeql_ingestion
 name: codeql ingestion
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can ingest scan results from [CodeQL](https://codeql.github.com/) into Harness STO. The following steps outline the basic workflow:

The **CodeQL** step supports only **Ingestion** scan mode, refer to [GitHub Advanced Security step documentation](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/github-advanced-security.md) for **Orchestration** and other GHAS tools such as **Dependabot**, **Secret Scanning**.
1. Run a CodeQL scan, either externally or as part of a Run step, and publish the results to SARIF.
2. Add the SARIF data to your pipeline. If you ran the scan outside the pipeline, do the following:
  1. In the stage where you ingest the results, go to **Overview** > **Shared Paths** and create a folder under `/shared` such as `/shared/scan_results`.
  2. Use a Run step to add your scan results to the shared folder.
3. Use a step to ingest the results.

This topic includes an that illustrates this workflow.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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B2+lpCldQilVT5VEbj8ycLps33zg4Ik0KrT58VJKqSykTU0RUiqB0so7MvIsYZZ+u2ipKUgVfurpT566kuOVlV+lXDDH6VgfG3udqooUBuX0jbUGr6bepbCpzY+XUkplId2kabxLgKUPr3w7P/859YGlX35m5kO5MVW9uU++LVl46PCpzs8pWViOU1uYWWPLHy+llMpC2kVL++u581ez4Jmaw44uLCw+fvJvOTStSblDJoglC2/cvCcLKaVUFvaV5qJMT89m2TOvAk2/a54FjD4fnUj+pYP+zp0H4y8nN2fhfVlIKaWysH807ayZ/+W6lCr53XsGrl8fiu4/cPzS5RudinlZSCmlsrBvdWnpR3Iu75dfXv45+/5jjoeHn0bToLt339HE5OLit7NnB2UhpZTad6afNSGXN06UV4FeuHgt28dEv3z9njliuTETxCyfdrLw5OkrW2Rh+x8vpZTad4Z217xwdH19vaF5H8Xq6lprx0wppT2kspBSSmntKgsppZTWrrKQUkpp7SoLKaWU1q6ykFJKae0qCymllNauspBSSmntKgsppZTWrvadoZRSWruaF1JKKa1dZSGllNLaVRZSSimtXWUhpZTS2lUWUkoprV1lIaWU0tpVFlJKKa1d/wLeyyNfnnAF+AAAAABJRU5ErkJggg==
