---
title: "ci-test-quarantine"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-quarantine.md
depth: 6
in_degree: 5
out_degree: 5
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to quarantine a failing or flaky test using the hcli tool
- How to view all currently quarantined tests in a repository
- How to remove a test from quarantine after fixing it
- How to automate quarantine decisions using test policies

## Before you beginDirect link to heading(before-you-begin)
- **Harness account access**: Account ID for your Harness account.
- **Personal Access Token \(PAT\)**: Required for API authentication. Go to [Manage API keys](../../../../../../harness-platform/new-experience/harness-platform-resources/automation/api/add-and-manage-api-keys.md) to create a PAT.
- **hcli installed**: Harness CLI tool must be available in your environment. Go to [Install and configure Harness CLI](https://app.gitbook.com/s/iHCl4N3pQkjhOYjQoOs7/harness-cli/cli/install) to download hcli for your operating system and architecture.

### Enable Quarantine in Your PipelineDirect link to heading(enable-quarantine-in-your-pipeline)

Many test steps are configured to fail the build when any test fails. When quarantine is enabled, Harness evaluates the test results and **ignores failures from quarantined tests when determining the step status**.

Quarantined tests still run and their results are recorded, but they will not cause the step to fail.

To enable this behavior, add the following environment variable to your test step:

Full pipeline example:

### When to QuarantineDirect link to heading(when-to-quarantine)

Situation

Quarantine?

Flaky test blocks every deployment

Yes

External service is temporarily down

Urgent release needed, will fix tomorrow

Test is slow but always passes

No, optimize it

Test fails consistently on all runs

No, fix the bug

### How Quarantine WorksDirect link to heading(how-quarantine-works)

Original Result

With Quarantine

Pipeline Impact

FAIL

PASS \(ignored\)

Does not block

PASS

No change

SKIP

The test still executes, you will see if it passes or fails—but failures are ignored for pipeline status.

### Quarantine a TestDirect link to heading(quarantine-a-test)

Use the `set` command with the `--quarantine=true` flag to quarantine a test:

**REPOSITORY URL FORMAT**

The `.git` suffix is optional. If omitted, it will be appended automatically.

**WHEN TO USE SUITE NAME**

Use the `--suite-name` parameter when your JUnit XML reports include a test suite structure, and you need to uniquely identify a test within a specific suite. This is helpful when the same test name appears in multiple suites.

**ENDPOINT VARIES BY INSTANCE**

The `--endpoint` value is based on your Harness instance domain: `https://<your-instance>/gateway/ti-service/`

For example, if you access Harness at `https://your-instance.harness.io`, use `https://your-instance.harness.io/gateway/ti-service/`.

### Required parametersDirect link to heading(required-parameters)
- `--account-id`: Your Harness account ID
- `--repo`: Repository URL \(with or without `.git` suffix\)
- `--endpoint`: TI service endpoint URL
- `--api-key`: Your Personal Access Token \(PAT\) starting with `pat.`
- `--class-name`: Test class name \(must match the class name in your JUnit XML report\)
- `--test-name`: Test method name \(must match the test name in your JUnit XML report\)
- `--quarantine`: Set to `true` to quarantine, `false` to remove from quarantine, or `unmark` to remove the marking entirely

### Optional parametersDirect link to heading(optional-parameters)
- `--suite-name`: Test suite name \(if the test belongs to a specific suite in your JUnit XML report\)
- `--org-id`: Organization ID \(if scoped to an organization\)
- `--project-id`: Project ID \(if scoped to a project\)

### View Quarantined TestsDirect link to heading(view-quarantined-tests)

### Required parametersDirect link to heading(required-parameters-1)
- `--account-id`: Your Harness account ID
- `--repo`: Repository URL \(with or without `.git` suffix\)
- `--endpoint`: TI service endpoint URL
- `--api-key`: Your Personal Access Token \(PAT\) starting with `pat.`

### Optional parametersDirect link to heading(optional-parameters-1)
- `--org-id`: Organization ID \(filters results to a specific organization\)
- `--project-id`: Project ID \(filters results to a specific project\)

Example output:

### Remove from QuarantineDirect link to heading(remove-from-quarantine)

After fixing the test, use the `set` command with `--quarantine=false`:
* * *

### Advanced: Set Multiple Test StatusesDirect link to heading(advanced-set-multiple-test-statuses)

The `set` command can update both flaky and quarantine status in a single command:

### Available valuesDirect link to heading(available-values)

`--flaky` and `--quarantine` accept `true`, `false`, and `unmark`:
- **true:** Mark the test with the status
- **false:** Remove the status from the test
- **unmark:** Remove any manual override and let auto-detection decide

### ExamplesDirect link to heading(examples)

Mark a test as flaky only:

Quarantine a test with suite name:

Remove quarantine marking entirely:
* * *

### Automate with PoliciesDirect link to heading(automate-with-policies)

Instead of manually quarantining tests, use [policies](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-policies.md) to automate:

This automatically quarantines any test that fails in the current pipeline execution.

### Best PracticesDirect link to heading(best-practices)

Practice

Why

Create a tracking issue

Every quarantined test needs an owner

Set a deadline

Quarantine should be temporary \(7 days max\)

Review weekly

Prevent accumulation of quarantined tests

Fix the root cause

Do not just quarantine—investigate and fix

## TroubleshootingDirect link to heading(troubleshooting)

Feature flag TI\_POLICY\_EVALUATION\_ENABLED is not enabled on my account

Quarantine requires the `TI_POLICY_EVALUATION_ENABLED` feature flag. Contact [Harness Support](mailto:support@harness.io) to enable it on your account.

Quarantined tests still blocking the pipeline

Verify that the feature flag is enabled and that the test is listed in the quarantine via `hcli test-management get`. Go to [Test Management Overview](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-management-overview.md) for CLI setup details.

## Next stepsDirect link to heading(next-steps)
- Go to [Test Policies](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-policies.md) to automate quarantine decisions.
- Go to [Flaky test detection](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-flaky-tests.md) to find quarantine candidates.
- Go to [Test management overview](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-management-overview.md) to learn about test management features.
- Go to [View tests](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/viewing-tests.md) to view test results in the build UI.

| [Previous Flaky Test Detection](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-flaky-tests.md) | [Next Test Policies](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-policies.md) |

Last updated 1 month ago

Was this helpful?
```
env:
 CI_ENABLE_QUARANTINED_TEST_SKIP: "true"
```
```bash
- run:
  script: |-
   pytest --junitxml=test-results.xml -v
   hcli test-reports upload test-results.xml
  env:
   CI_ENABLE_QUARANTINED_TEST_SKIP: "true"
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
   envVariables:
    CI_ENABLE_QUARANTINED_TEST_SKIP: "true"
```
```bash
hcli test-management set \

 --account-id="$HARNESS_ACCOUNT_ID" \

 --repo="<URL_for_your_repo>" \

 --endpoint="https://<your-instance>/gateway/ti-service/" \

 --class-name="com.example.PaymentTest" \

 --test-name="testRefundTimeout" \

 --quarantine=true
```
```php
hcli test-management get \

 --api-key="$HARNESS_PAT"
```
```
Found 6 quarantined test(s):
 - com.taskmanager.FlakyTest::flakyTest1
 - com.taskmanager.FlakyTest::Flaky Test 2: Timing sensitive
 - com.taskmanager.FlakyTest::Flaky Test 3: Random number comparison
 - com.taskmanager.service.WorkItemServiceTest::Flaky test that randomly fails
Page 1 of 1 (total: 6 tests)
```
--quarantine=false
```bash
 --flaky=true \

 --class-name="tests.TestSuite" \

 --test-name="test_method" \

 --suite-name="com.example.PaymentTestSuite" \

 --quarantine=unmark \

```
[
{
"when": ["test failed"],
"action": ["mark quarantine"]
}
]
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**PREREQUISITES**

Test Quarantine requires the feature flag `TI_POLICY_EVALUATION_ENABLED` to be enabled on your account.

Contact [Harness Support](mailto:support@harness.io) to enable the feature flag.

When an unstable test blocks every deployment, quarantine lets you bypass it while you investigate. Quarantined tests still run, so you see if they are fixed, but their failures do not block the pipeline.

**QUARANTINE IS TEMPORARY**

Create a tracking issue with a deadline for every quarantined test. Quarantined tests represent untested code paths.