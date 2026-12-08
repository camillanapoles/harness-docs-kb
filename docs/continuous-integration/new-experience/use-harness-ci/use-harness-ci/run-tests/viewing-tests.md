---
title: "viewing-tests"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md
depth: 5
in_degree: 24
out_degree: 17
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to publish test results to the Tests tab in JUnit XML format
- How to view Test Intelligence selection data and the call graph
- How to publish test reports to the Artifacts tab using the Artifact Metadata Publisher plugin
- How to use the `parse-test-reports` plugin to fail a pipeline on test failures

## Before you beginDirect link to heading(before-you-begin)
- **Harness CI pipeline**: A [CI pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md) that runs tests.
- **JUnit XML test reports**: Steps in your pipeline that produce test reports in JUnit XML format. Go to [Format test reports](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-report-ref.md) for formatting details.

### Publish reports to the Tests tabDirect link to heading(publish-reports-to-the-tests-tab)

To publish test results and view them in Harness, you must produce [test reports in JUnit XML format](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-report-ref.md) and add the **Report Paths** specification to the step, for example:

```
       - step:
         type: Run
         name: Tests
         identifier: tests
         ...
         reports:
          type: JUnit
          spec:
           paths:
            - /path/to/test/report.xml
```
The **Tests** tab displays test results from reports in JUnit XML or TRX format \(TRX reports are automatically converted to JUnit XML\). For information about formatting unit test reports, go to [Format test reports](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-report-ref.md).

After a build runs, you can review test reports on the **Tests** tab on the [Build details page](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md). The content differs for **Run** and **Test** steps.

### Results from Run stepsDirect link to heading(results-from-run-steps)

If you used a **Run** step, the **Tests** tab contains information about the total number of tests, the failure rate, and a list of failed tests. You can hover over individual failed test to view additional details about the failure.

If you ran tests in multiple steps/stages, or parallel steps/stages, use the **Step/Stage** dropdown menu to switch between reports from different steps or stages.

### Results from Test steps with Test IntelligenceDirect link to heading(results-from-test-steps-with-test-intelligence)

If you are using [Test Intelligence for your unit tests](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/ti-overview.md), the **Tests** tab contains information unique to Test Intelligence. In addition to the test results, you can also get information about which tests were selected by Test Intelligence and why Test Intelligence selected those tests.

The first run with TI does not include test selection, because Harness must establish a baseline for comparison in future runs. On subsequent runs, Harness can use the baseline to select relevant tests based on the content of the code changes.

Your first TI run will not report selected tests. Subsequent runs can report selected tests, if any are selected. For more information, go to .

Expand the sections below to learn more about the information available on the **Tests** tab for Test Intelligence.

Test Execution Overview

This section provides an overview of **Total Tests**, number of **Selected Tests**, total **Duration** of all tests, and **Time Saved**.

**Duration** reflects the sum of CPU time taken for all tests to complete. The values are collected as-is from the JUnit report, and they don't correspond with wall-clock time. In contrast, the pipeline execution time is a measure of wall-clock time. Therefore, it is possible that the **Duration** may exceed the total pipeline execution time.

Test Execution Result

This section provides a graphical representation of successful and failed tests.

Test Selection Breakdown

Test Intelligence analyzes changes to source files and test files in the codebase and then runs only the tests that are relevant to the detected changes. This section reports how many tests ran based on the different the types of code changes included in this build:
- **Correlated with Code Changes**: The number of tests that ran due to changes in the codebase.
- **New Tests**: The number of tests that ran because they are new.
- **Updated Tests**: The number of tests that ran because there was a change to the actual test code or content.

Test Execution

This section provides a detailed list of all tests, including class methods and test methods.

Initially, the list shows only failed tests. To see all tests, toggle **Show all Tests**.

You can sort the list by failure rate, duration, and total tests. You can also expand test suites to see details about individual tests in that suite.

Call Graph

Select **Expand graph** to view the TI Visualization, which shows why a specific test was selected and the reason behind every test selection. Purple nodes represent tests. Select any test \(purple node\) to see all the classes and methods covered by that test. Blue nodes represent changes to classes and methods that caused TI to select that test.

The call graph can be empty if:
- You just enabled Test Intelligence. Your first TI run will not report selected tests. Subsequent runs can report selected tests, if any are selected. The first run with TI does not include test selection, because Harness must establish a baseline for comparison in future runs. On subsequent runs, Harness can use the baseline to select relevant tests based on the content of the code changes.
- TI selected all tests. Lots of code changes and changes to certain files cause TI to select all tests. In this case, no call graph is generated because it would be too large and not useful.

For more information about how and when TI selects tests, go to .

### View reports on the Artifacts tabDirect link to heading(view-reports-on-the-artifacts-tab)

For reports that can't be published to the **Tests** tab, you can use the [Artifact Metadata Publisher plugin](https://github.com/drone-plugins/artifact-metadata-publisher) to publish reports to the **Artifacts** tab on the [Build details page](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md). You can [publish any URL to the Artifacts tab](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/artifacts-tab.md).

To publish a test report to the **Artifacts** tab, you must:
<details>
<summary>Menu</summary>

1. Include steps in your pipeline that run tests and produce test reports.
2. Add a step to upload the report artifact to cloud storage, such as:
  - [Upload Artifacts to GCS](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-gcs-step-settings.md)
  - [Upload Artifacts to S3](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-s3.md)
  - [Upload Artifacts to Sonatype Nexus](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-sonatype-nexus.md)
  - [Upload Artifacts to JFrog Artifactory](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-jfrog.md)
3. Add a [Plugin step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/plugin-step-settings-reference.md) that uses the `artifact-metadata-publisher` plugin, configured as follows:
  - **Name:** Enter a name.
  - **Container Registry:** Select a Docker connector.
  - **Image:** Enter `plugins/artifact-metadata-publisher`.
  - **Settings:** Add the following two settings as key-value pairs:
   - `file_urls`: Provide the URL to the artifact that was uploaded in the **Upload Artifacts** step. If you uploaded multiple artifacts, you can provide a list of URLs.
   - `artifact_file`: Provide any `.txt` file name, such as `artifact.txt` or `url.txt`. This is a required setting that Harness uses to store the artifact URL and display it on the **Artifacts** tab. This value is not the name of your uploaded artifact, and it has no relationship to the artifact object itself.

1. Include steps in your pipeline that run tests and produce test reports.
2. Add a step to upload the report artifact to cloud storage, such as:
  - [Upload Artifacts to GCS](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-gcs-step-settings.md)
  - [Upload Artifacts to S3](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-s3.md)
  - [Upload Artifacts to Sonatype Nexus](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-sonatype-nexus.md)
  - [Upload Artifacts to JFrog Artifactory](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/build-and-upload-artifacts/upload-artifacts/upload-artifacts-to-jfrog.md)
3. Add a [Plugin step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/use-drone-plugins/plugin-step-settings-reference.md) that uses the `artifact-metadata-publisher` plugin, for example:

</details>


### Parse JUnit tests resultsDirect link to heading(parse-junit-tests-results)

The `parse-test-reports` plugin is a Harness plugin designed to parse JUnit XML test reports and fail the pipeline if any test failures are detected. This plugin ensures that the entire test suite runs, even if failures occur, by deferring the detection of failures to a later step in the pipeline. The plugin scans directories specified by input globs for JUnit XML test reports, and will exit with status 1 if it finds any test failures.

**How it works**
1. Set the failure strategy of the step that runs the tests to ignore failures.
2. Use the parse-test-reports plugin in a subsequent Plugin step to scan the test report directories set in the plugin, and fail the build if any failures are found.

**Usage Example**

In the above example, Harness will scan for JUnit XML test reports in folder1 and folder2, and will fail \(exit status 1\) in case failures are detected in the JUnit XML test reports found in the folders scanned.

### Test report dashboardDirect link to heading(test-report-dashboard)

Currently, the Unit Test Metrics dashboard is behind the feature flag `CI_TI_DASHBOARDS_ENABLED`. Contact [Harness Support](mailto:support@harness.io) to enable the feature.

The **Unit Test Metrics** dashboard aggregates data from test reports in JUnit XML format. The dashboard reports the overall failure rate and the overall success rate. The dashboard breaks down failure data by pipeline, Git repo, and test. You can filter by project, pipeline, and date range.

You can find this and other [dashboards](../../../../../harness-platform/new-experience/harness-platform-resources/harness-dashboards/dashboard-legacy/dashboards-overview.md) under the **Dashboards** section of your Harness account.

## TroubleshootingDirect link to heading(troubleshooting)

Test suites incorrectly parsed

Go to in the CI Knowledge Base.

Test reports missing

Go to in the CI Knowledge Base.

Test report truncated

Go to in the CI Knowledge Base.

Multiple test report paths

Go to in the CI Knowledge Base.

Test Intelligence call graph is empty

Go to in the CI Knowledge Base.

## Next stepsDirect link to heading(next-steps)
- Go to [Format test reports](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-report-ref.md) to learn which report formats are supported.
- Go to [Test management](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management.md) to upload and manage test results.
- Go to [Flaky test detection](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-flaky-tests.md) to identify and manage flaky tests.
- Go to [Build details](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md) to view full build logs and artifacts.

| [Previous Format test reports](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-report-ref.md) | [Next Split tests in Run steps](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/speed-up-ci-test-pipelines-using-parallelism.md) |

Last updated 25 days ago

Was this helpful?
```
- step:
  type: Plugin
  name: publish artifact metadata
  identifier: publish_artifact_metadata
  spec:
   connectorRef: YOUR_IMAGE_REGISTRY_CONNECTOR
   image: plugins/artifact-metadata-publisher ## Required.
   settings:
    file_urls: ## Provide the URL to the artifact that was uploaded in the Upload Artifacts step. If you uploaded multiple artifacts, you can provide a list of URLs.
    artifact_file: artifact.txt ## Provide any '.txt' file name. Harness uses this to store the artifact URL and display it on the Artifacts tab. This value is not the name of your uploaded artifact, and it has no relationship to the artifact object itself.
```
```
- step:
  type: Plugin
  name: Parse Test Reports Plugin
  identifier: Parse_Test_Reports_Plugin
  spec:
   connectorRef: dockerConnector
   image: plugins/test-analysis:latest
   settings:
    test_globs: folder1/*.xml, folder2/*.xml # paths to junit results
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Your CI pipelines can run tests in [Run steps](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-step-settings.md) and [Test steps](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/tests-v2.md). In Harness, test results can be published to the [Build details page](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/viewing-builds.md) on either the **Tests** tab or the **Artifacts** tab.