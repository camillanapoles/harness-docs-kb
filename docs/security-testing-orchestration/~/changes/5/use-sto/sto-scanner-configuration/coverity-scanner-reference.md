---
title: "coverity-scanner-reference"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/coverity-scanner-reference.md
depth: 6
in_degree: 7
out_degree: 14
images_b64: 1
---
### Important notes for running Coverity scans in STODirect link to heading(important-notes-for-running-coverity-scans-in-sto)

#### Root access requirementsDirect link to heading(root-access-requirements)

You need to run the scan step with root access if either of the following apply:
- You need to add trusted certificates to your scan images at runtime.

You can utilize custom STO scan images and pipelines to run scans as a non-root user. For more details, refer [Configure your pipeline to use STO images from private registry](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/configure-pipeline-to-use-sto-images-from-private-registry.md).

#### For more informationDirect link to heading(for-more-information)

The following topics contain useful information for setting up scanner integrations in STO:
- [What's supported in STO](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/sto-deployments.md)
- [Security Testing Orchestration FAQs](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/faqs.md)
- [Optimize STO pipelines](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/optimize-sto-pipelines.md)

### Coverity step configurationDirect link to heading(coverity-step-configuration)

The following steps outline the recommended workflow:
1. Add a Build or Security stage to your pipeline.
2. Add a Run step to upload your Coverity scan results to the pipeline workspace.
3. Add a Coverity step after the Run step and then configure it as described below.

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

In the **Additional Configuration** settings, you can use the following options:
#### Advanced settingsDirect link to heading(advanced-settings)

In the **Advanced** settings, you can use the following options:
- [Conditional Execution](../../../../../../harness-platform/use-harness-platform/pipelines/step-skip-condition-settings.md)
- [Failure Strategy](../../../../../../harness-platform/use-harness-platform/pipelines/failure-handling/define-a-failure-strategy-on-stages-and-steps.md)
- [Looping Strategy](../../../../../../harness-platform/use-harness-platform/pipelines/looping-strategies/looping-strategies-matrix-repeat-and-parallelism.md)
- [Policy Enforcement](../../../../../../harness-platform/use-harness-platform/governance/policy-as-code/harness-governance-overview.md)

### YAML pipeline exampleDirect link to heading(yaml-pipeline-example)

The following pipeline example illustrates an ingestion workflow. It consists of two steps:
- A Run step that generates a simple Coverity data file.
- A Coverity step that ingests the XML data.

![][img-1]

| [Previous CodeQL step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/codeql-scanner-reference.md) | [Next Data Theorem step configuration](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/data-theorem-scanner-reference.md) |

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
 name: coverity-example
 identifier: coverityexample
 projectIdentifier: STO
 orgIdentifier: default
 tags: {}
 stages:
  - stage:
    name: coverity-ingest
    identifier: coverityingest
    description: ""
    type: SecurityTests
    spec:
     cloneCodebase: false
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
         name: generate_coverity_results_file
         identifier: Run_1
         spec:
          shell: Sh
          command: |-
           cat <<EOF >> coverity-results.xml
           <?xml version='1.0' encoding='UTF-8'?>
           <cov:exportedProjectDefects xmlns:cov="http://coverity.com">
             <cov:mergedDefect cid="153368" type="Resource leak" impact="High" status="New" firstDetected="10/24/15" owner="Unassigned" classification="Unclassified" severity="High" action="Undecided" displayComponent="Other" category="Resource leaks" file="/webgoat-container/src/main/java/org/owasp/webgoat/session/UserDatabase.java" function="UserDatabase.getUsers" checker="RESOURCE_LEAK" occurrenceCount="1" cwe="404" externalReference="" issueKind="Various" Language="Java" LineNumber="132" Score=""/>
             <cov:mergedDefect cid="59180" type="Explicit null dereferenced" impact="Medium" status="New" firstDetected="09/20/14" owner="Unassigned" classification="Unclassified" severity="Medium" action="Undecided" displayComponent="Other" category="Null pointer dereferences" file="/webgoat-container/src/main/java/org/owasp/webgoat/session/WebgoatProperties.java" function="WebgoatProperties.main" checker="FORWARD_NULL" occurrenceCount="1" cwe="476" externalReference="" issueKind="Quality" Language="Java" LineNumber="143" Score=""/>
           </cov:exportedProjectDefects>
           EOF
       - step:
         type: Coverity
         name: ingest_coverity_data
         identifier: ingest_coverity_data
         spec:
          mode: ingestion
          config: default
          target:
           type: repository
           name: coverity-test
           variant: test
          advanced:
           log:
            level: info
          ingestion:
           file: coverity-results.xml
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can ingest scan results from [Coverity Scan](https://scan.coverity.com/) into Harness STO.

<!-- BASE64_IMAGES_START -->
[img-1]: data:image/png;base64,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
