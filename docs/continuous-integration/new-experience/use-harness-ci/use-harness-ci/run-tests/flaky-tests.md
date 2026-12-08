---
title: "flaky-tests"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/flaky-tests.md
depth: 5
in_degree: 2
out_degree: 7
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to configure the Test Analysis Plugin in a Harness CI Plugin step
- How to define a quarantine list to prevent known flaky tests from failing the pipeline
- How to use the `fail_on_quarantine` setting to control build failure behavior
- How to interpret the plugin's output variables for test counts

## Before you beginDirect link to heading(before-you-begin)
- **Harness CI pipeline**: A [CI pipeline](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/prep-ci-pipeline-components.md) with a [Build stage](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/set-up-build-infrastructure/ci-stage-settings.md).
- **Test steps**: Steps in your pipeline that generate JUnit XML test reports.
- **Docker connector**: A Harness Docker connector to pull the Test Analysis Plugin image.

**How it works**
1. Set the failure strategy of the step that runs the tests to ignore failures.
2. Use the plugin in a subsequent Plugin step to scan the test report directories set in the plugin, and fail the build if any failures are found.

## Usage exampleDirect link to heading(usage-example)

Below is an example configuration for using the Test Analysis Plugin with `fail_on_quarantine` set to `true`, to consider flaky tests.

## Plugin Input SettingsDirect link to heading(plugin-input-settings)
- `test_globs`: Path\(s\) including the JUnit test results to parse \(e.g., folder1/*.xml, folder2/*.xml\).
- `quarantine_file`: Public URL or local path to the quarantine file \(e.g., quarantinelist.yaml\).
- `fail_on_quarantine`: Enables flaky tests mode \(e.g., true to activate the quarantine logic\).

When `fail_on_quarantine` is set to `false` or omitted, the plugin scans the directories specified by input globs for JUnit XML test reports, and will exit with status 1 if it finds any test failures. Go to for details.

## Quarantine List FormatDirect link to heading(quarantine-list-format)

The quarantine list should be structured in YAML format as follows. This list contains tests that are known to be flaky and should not cause the pipeline to fail.

### Quarantine List FieldsDirect link to heading(quarantine-list-fields)

Each entry in the quarantine list includes the following fields:
- `classname`: The fully qualified name of the test class.
- `name`: The name of the specific test method.
- `start_date`: The date from which the test is considered flaky. It should be formatted as YYYY-MM-DD. This is an optional field.
- `end_date`: The date until which the test is considered flaky. It should also be formatted as YYYY-MM-DD. This is an optional field.
- `meta`: This field is meant for any additional metadata that the customer may wish to include, such as notes or comments about the test. This field is ignored by the plugin's processing logic, meaning it does not affect the functionality of the quarantine mechanism. This is an optional field.

If `start_date` and `end_date` are provided, if a test listed in the quarantine list fails but the failure occurs outside of the defined date range, the plugin will treat this as a failure and fail the step accordingly. This ensures that only tests recognized as flaky during their specified period will not impact the CI process negatively

A sample quarantine file can be found at the following URL: [Quarantine List Example](https://github.com/harness-community/parse-test-reports/blob/main/quarantinelist.yaml).

## Plugin Output VariablesDirect link to heading(plugin-output-variables)

The plugin will publish the following output variables:
- TOTAL\_TEST\_COUNT: Total number of tests run, including all individual test cases.
- FAIL\_COUNT: Number of tests that failed.
- PASS\_COUNT: Number of successful tests.
- SKIPPED\_COUNT: Number of tests that were skipped.
- ERROR\_COUNT: Number of tests that encountered errors.

If multiple XML files are parsed, the counts for these output variables will be aggregated across all files.

## TroubleshootingDirect link to heading(troubleshooting)

Plugin not failing the pipeline when tests fail

Ensure `fail_on_quarantine` is set to `true` and that the step running the tests has its failure strategy set to ignore failures. The plugin must run as a subsequent step after the test step.

Quarantine list not being recognized

Verify that the `quarantine_file` setting points to a valid public URL or local path, and that the YAML structure matches the format documented in the section.

## Next stepsDirect link to heading(next-steps)
- Go to [Flaky Test Detection](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-flaky-tests.md) to manage flaky tests using built-in Test Management features.
- Go to [Test quarantine](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-quarantine.md) to quarantine failing tests so they do not block pipelines.
- Go to [Run tests in CI pipelines](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/run-tests-in-ci.md) to learn about running tests with Run steps and Test steps.

| [Previous Tutorial - Test a FastAPI project](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/ci-fastapi-test.md) | [Next Run Tests step](../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/tests-v1.md) |

Last updated 1 month ago

Was this helpful?
```bash
- step:
  type: Plugin
  name: Test Analysis Plugin
  identifier: Plugin_1
  spec:
   connectorRef: Plugins_Docker_Hub_Connector
   image: plugins/test-analysis:latest
   settings:
    test_globs: folder1/*.xml, folder2/*.xml # path(s) including the JUnit tests results to parse
    quarantine_file: quarantinelist.yaml # Public URL or local path to the quarantine file
    fail_on_quarantine: true # enable flaky tests mode
- step:
  identifier: verify_output_variables
  type: Run
  name: Verify Output Variables
  spec:
   shell: Sh
   command: |- #Print the output variables exposed by this plugin
    #!/bin/sh
    echo "Test Analysis Plugin Results:"
    echo "Total Tests: <+steps.Plugin_1.output.outputVariables.TOTAL_TESTS>"
    echo "Passed Tests: <+steps.Plugin_1.output.outputVariables.PASSED_TESTS>"
    echo "Failed Tests: <+steps.Plugin_1.output.outputVariables.FAILED_TESTS>"
    echo "Skipped Tests: <+steps.Plugin_1.output.outputVariables.SKIPPED_TESTS>"
    echo "Error Tests: <+steps.Plugin_1.output.outputVariables.ERROR_TESTS>"
```
```
quarantine_tests:
 - classname: JUnitXmlReporter.helper
  name: TestOne
  start_date: 2024-01-01
  end_date: 2025-12-31
  meta:
 - classname: JUnitXmlReporter.constructor
  name: TestTwo
  start_date: 2023-05-01
  end_date: 2025-11-30
  meta:
 # Additional entries...
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The [Test Analysis Plugin](https://github.com/harness-community/parse-test-reports/blob/main/README.md) is designed to enhance test reporting capabilities within the Harness CI pipeline. It processes JUnit XML test reports, allowing for the management of flaky tests through a quarantine list. By leveraging the `fail_on_quarantine` setting, the plugin can determine whether to fail the pipeline based on tests that are not present in a specified quarantine list.