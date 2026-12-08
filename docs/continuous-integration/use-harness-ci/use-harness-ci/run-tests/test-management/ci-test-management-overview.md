---
title: "macOS (Apple Silicon) <a href=\"#macos-apple-silicon\" id=\"macos-apple-silicon\"></a>"
path: /continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-management-overview.md
depth: 5
in_degree: 2
out_degree: 4
images_b64: 0
---
# macOS (Apple Silicon) <a href="#macos-apple-silicon" id="macos-apple-silicon"></a>
curl -fsSL -o hcli "https://storage.googleapis.com/harness-ti/hcli/v0.16/hcli-darwin-arm64"
chmod +x hcli

# macOS (Intel) <a href="#macos-intel" id="macos-intel"></a>
curl -fsSL -o hcli "https://storage.googleapis.com/harness-ti/hcli/v0.16/hcli-darwin-amd64"
chmod +x hcli

# Linux (amd64) <a href="#linux-amd64" id="linux-amd64"></a>
curl -fsSL -o hcli "https://storage.googleapis.com/harness-ti/hcli/v0.16/hcli-linux-amd64"
chmod +x hcli

# Linux (arm64) <a href="#linux-arm64" id="linux-arm64"></a>
curl -fsSL -o hcli "https://storage.googleapis.com/harness-ti/hcli/v0.16/hcli-linux-arm64"
chmod +x hcli

# Windows (amd64) <a href="#windows-amd64" id="windows-amd64"></a>
curl -fsSL -o hcli.exe "https://storage.googleapis.com/harness-ti/hcli/v0.16/hcli-windows-amd64.exe"
```
```bash
- run:
script: |-
pytest --junitxml=test-results.xml -v
hcli test-reports upload test-results.xml
```
```
- step:
type: Run
name: Run Tests
spec:
shell: Sh
command: |
./gradlew clean test
hcli test-reports upload "build/test-results/test/*.xml"
```
```bash
- run:
script: |-
go install github.com/jstemmer/go-junit-report/v2@latest
go test -v ./... 2>&1 | go-junit-report > report.xml
hcli test-reports upload report.xml
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to understand test management features and key capabilities
- How the test management workflow integrates with CI pipelines
- How to set up test result uploads using the Harness CLI

## Before you beginDirect link to heading(before-you-begin)
- **Feature flag**: The `TI_POLICY_EVALUATION_ENABLED` feature flag must be enabled on your account. Contact [Harness Support](mailto:support@harness.io) to enable it.

**FEATURE FLAGS AND PREREQUISITES**
- **Flaky Test Detection, Quarantine, and Policies** require the feature flag `TI_POLICY_EVALUATION_ENABLED` to be enabled on your account.

Contact [Harness Support](mailto:support@harness.io) to enable feature flags.

## Test managementDirect link to heading(test-management)

CI pipelines generate large volumes of test data, but most teams lack visibility and control over test health. Unstable tests block releases, resulting in failing pipelines, slow delivery and limited insights into coverage making it hard to understand real risk.

Harness Test Management turns test results into a **complete test health system**. After you upload test results, Harness continuously analyzes execution history to detect flaky tests, enforce automated policies, enable safe quarantine, and provide coverage insights across builds and pull requests.

This allows teams to keep pipelines fast and reliable while continuously improving test quality and release confidence.

### Test management workflowDirect link to heading(test-management-workflow)

Test Management follows a simple lifecycle:
1. Upload test results from your pipeline.
2. Build historical test intelligence across executions.
3. Detect instability automatically \(flaky tests\).
4. Apply governance rules with policies.
5. Unblock pipelines safely using quarantine.
6. Measure test effectiveness with code coverage.

Once enabled, this workflow runs continuously without requiring changes from developers.

### Key featuresDirect link to heading(key-features)

Capability

What It Does

Value

**Flaky Detection**

Continuously analyzes historical test results to identify tests with inconsistent pass/fail behavior across runs and environments

Eliminates trust issues in CI by surfacing unreliable tests early and reducing wasted debugging time

**Quarantine**

Automatically isolates identified flaky tests from pipeline pass/fail status while continuing to execute and track them

Preserves delivery velocity without hiding risk, enabling teams to ship while fixing test instability

**Policies**

Applies user-defined rules to automatically mark or quarantine tests based on failures, flakiness, or performance signals

Automates governance and enforces consistent quality standards without manual intervention

**Code Coverage**

Collects and visualizes test coverage for you builds, to show how much code is exercised by tests

Increases release confidence by quantifying risk and guiding targeted improvements to test quality

### How it worksDirect link to heading(how-it-works)

Test Management is powered by the Harness CLI \(`hcli`\) and supports the following functions:
1. Stores test execution history per repository
2. Analyzes test behavior within a 14-day observation window
3. Detects flaky tests when the same test passes and fails on the same commit
4. Evaluates policies during pipeline test execution
5. Tracks quarantined tests without blocking releases
6. Displays coverage insights in pipeline executions and PRs

### Key CLI CommandsDirect link to heading(key-cli-commands)

Test Management is powered by the Harness CLI \(`hcli`\).

Some commands are typically used inside your CI pipelines \(for example uploading test results or coverage on every PR\), while others are usually run by platform or QA teams from a local environment or admin pipeline \(for example managing policies\).

CLI Endpoint

Purpose

Example

`hcli test-reports`

Upload and manage test result data from pipelines

`hcli test-reports upload test-results.xml`

`hcli cov`

Analyze and upload code coverage reports

`hcli cov upload --file=coverage.out ...`

`hcli test-management flaky`

View and manage flaky test status

`hcli test-management flaky get ...`

`hcli test-management quarantine`

Manage quarantined tests

`hcli test-management quarantine set ...`

`hcli test-management policy`

Configure automated test policies

`hcli test-management policy set ...`

To explore all available commands and options, use `--help`:

### Installing hcliDirect link to heading(installing-hcli)

`hcli`**is available automatically when running builds through Harness using any build infrastructure.**

For **local usage**, download the binary:

Move to your PATH or use directly: `./hcli --help`

### Quick setupDirect link to heading(quick-setup)

Automatic Flaky Test detection will be enabled by default.
1. Run tests in you pipeline.
2. Upload test results to Harness.

## TroubleshootingDirect link to heading(troubleshooting)

Test Management features do not appear after enabling the feature flag

Contact [Harness Support](mailto:support@harness.io) to verify that the `TI_POLICY_EVALUATION_ENABLED` feature flag is enabled on your account.

## Next stepsDirect link to heading(next-steps)
- Go to [Upload Test Results](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-reports.md) to upload test results from your pipeline.
- Go to [Flaky Test Detection](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-flaky-tests.md) to understand flaky test behavior.
- Go to [Test Policies](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-policies.md) to configure automated rules.

| [Previous Test Management](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management.md) | [Next Upload Test Results](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-reports.md) |

Last updated 1 month ago

Was this helpful?
```bash
hcli --help
hcli test-management --help
hcli cov --help
```
```