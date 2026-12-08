---
title: "ci-test-reports"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-reports.md
depth: 6
in_degree: 5
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to upload test results to Harness in JUnit XML format
- How to configure the upload command for Python, Java, Go, and .NET pipelines
- How to view uploaded test results on the Tests tab
- How to troubleshoot common upload issues

## Before you beginDirect link to heading(before-you-begin)
- **Harness CI pipeline**: A CI pipeline with a Build stage and test execution steps configured.
- **Test runner**: Tests that produce output in JUnit XML format \(pytest, Gradle, go-junit-report, dotnet test, or similar\).

## Upload Test ResultsDirect link to heading(upload-test-results)

Uploading test results to Harness enables flaky test detection, test history tracking, and visibility in the **Tests** tab. This is the foundation for all test management features.

### Supported FormatsDirect link to heading(supported-formats)

Format

Languages

JUnit XML

Java, Python, Go, Node.js, and most languages

### Pipeline ExamplesDirect link to heading(pipeline-examples)

### View ResultsDirect link to heading(view-results)

After the stage uploading tests completes:
1. Open the pipeline execution
2. Click the **Tests** tab

You will see:

Column

Description

Test Name

Fully qualified test name

Status

Pass, Fail, or Skip

Duration

How long the test took

**FLAKY** badge

Appears if the test has inconsistent results

Use **Filter → Flaky** to show only flaky tests.

### Command ReferenceDirect link to heading(command-reference)

Parameter

Example

File path

Single file

Glob pattern

`"**/test-results/*.xml"`

Multiple files \(use quotes\)

## TroubleshootingDirect link to heading(troubleshooting)

Tests not appearing after upload

Verify the file path is correct and the XML format is valid.

Glob pattern not matching files

Use quotes around glob patterns: `"build/**/*.xml"`

Upload fails silently

Add the `--verbose` flag to the upload command to see detailed output.

## Next stepsDirect link to heading(next-steps)
- Go to [Flaky Test Detection](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-flaky-tests.md) to view tests detected as flaky automatically.
- Go to [Test Quarantine](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-quarantine.md) to unblock deployments by isolating failing tests.
- Go to [Format test reports](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-report-ref.md) to learn about supported JUnit XML report formats.
- Go to [View tests](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md) to explore test results in the Harness UI.

| [Previous Test Management Overview](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-management-overview.md) | [Next Flaky Test Detection](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-flaky-tests.md) |

Last updated 1 month ago

Was this helpful?
```bash
- run:
  script: |-
   # Install dependencies
   pip install pytest

   # Run tests with JUnit output
   hcli htx -- pytest tests/ --junitxml=test-results.xml -v

   # Upload to Harness
   hcli test-reports upload test-results.xml
```
```
- step:
  type: Run
  name: Run Tests
  spec:
   shell: Sh
   command: |
    hcli htx -- ./gradlew clean test
    hcli test-reports upload "build/test-results/test/*.xml"
```
```bash
- run:
  script: |-
   # Install JUnit reporter
   go install github.com/jstemmer/go-junit-report/v2@latest

   # Run tests and convert output to JUnit XML
   hcli htx -- go test -v ./... 2>&1 | go-junit-report > report.xml

   # Upload to Harness
   hcli test-reports upload report.xml
```
```bash
- run:
  script: |-
   # Run tests with TRX output (converts to JUnit)
   dotnet test --logger "junit;LogFilePath=test-results.xml"

```
hcli test-reports upload <file-or-glob>
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.