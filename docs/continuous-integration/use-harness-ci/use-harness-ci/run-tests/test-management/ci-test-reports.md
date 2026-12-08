---
title: "ci-test-reports"
path: /continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-reports.md
depth: 5
in_degree: 4
out_degree: 3
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to upload test results to Harness using the hcli tool
- How to view test results in the Tests tab
- What JUnit XML formats are supported

## Before you beginDirect link to heading(before-you-begin)
- **hcli**: The Harness CLI \(hcli\) must be available in your build environment.

**PREREQUISITES**

No additional feature flags or environment variables are required to use hcli commands for uploading test results.

## Upload test resultsDirect link to heading(upload-test-results)

Uploading test results to Harness enables flaky test detection, test history tracking, and visibility in the **Tests** tab. This is the foundation for all test management features.

### Supported formatsDirect link to heading(supported-formats)

Format

Languages

JUnit XML

Java, Python, Go, Node.js, and most languages

### Pipeline examplesDirect link to heading(pipeline-examples)

### View resultsDirect link to heading(view-results)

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

### Command referenceDirect link to heading(command-reference)

Parameter

Example

File path

Single file

Glob pattern

`"**/test-results/*.xml"`

Multiple files \(use quotes\)

## TroubleshootingDirect link to heading(troubleshooting)

Tests are not appearing in the Tests tab

Verify the file path is correct and the XML format is valid. Use quotes around glob patterns: `"build/**/*.xml"`. Add the `--verbose` flag to see detailed upload output.

## Next stepsDirect link to heading(next-steps)
- Go to [Flaky Test Detection](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-flaky-tests.md) to view tests detected automatically.
- Go to [Test Quarantine](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-quarantine.md) to unblock deployments with quarantined tests.

| [Previous Test Management Overview](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-management-overview.md) | [Next Flaky Test Detection](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-flaky-tests.md) |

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