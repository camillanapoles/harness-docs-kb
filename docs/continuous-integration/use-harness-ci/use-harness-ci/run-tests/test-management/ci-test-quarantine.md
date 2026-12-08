---
title: "ci-test-quarantine"
path: /continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-quarantine.md
depth: 5
in_degree: 4
out_degree: 3
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to enable test quarantine in your pipeline
- How to quarantine and remove tests using the Harness CLI
- How to view quarantined tests
- How to automate quarantine decisions with policies

## Before you beginDirect link to heading(before-you-begin)
- **Harness account**: You need your Harness account ID.
- **Personal Access Token \(PAT\)**: Required for CLI authentication. Go to [Manage API keys](../../../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) to create a PAT.
- **hcli**: The Harness CLI must be installed. Go to [Install and configure Harness CLI](https://app.gitbook.com/s/3F2TpHXhur2QtQnORSM9/use-harness-platform/automation/cli/install) to download hcli.

**PREREQUISITES**

Test Quarantine requires the feature flag `TI_POLICY_EVALUATION_ENABLED` to be enabled on your account.

Contact [Harness Support](mailto:support@harness.io) to enable the feature flag.

## Test quarantineDirect link to heading(test-quarantine)

When an unstable test blocks every deployment, quarantine lets you bypass it while you investigate. Quarantined tests still run, so you see if they are fixed, but their failures do not block the pipeline.

**QUARANTINE IS TEMPORARY**

Create a tracking issue with a deadline for every quarantined test. Quarantined tests represent untested code paths.

### PrerequisitesDirect link to heading(prerequisites)

Before using test quarantine commands, ensure you have:
- **Harness account access:** Account ID for your Harness account.
- **Personal Access Token \(PAT\):** Required for API authentication. Go to [Manage API keys](../../../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) to create a PAT.
- **hcli installed:** Harness CLI tool must be available in your environment. Go to [Install and configure Harness CLI](https://app.gitbook.com/s/3F2TpHXhur2QtQnORSM9/use-harness-platform/automation/cli/install) to download hcli for your operating system and architecture.
* * *

### Enable quarantine in your pipelineDirect link to heading(enable-quarantine-in-your-pipeline)

Many test steps are configured to fail the build when any test fails. When quarantine is enabled, Harness evaluates the test results and **ignores failures from quarantined tests when determining the step status**.

Quarantined tests still run and their results are recorded, but they will not cause the step to fail.

To enable this behavior, add the following environment variable to your test step:

Full pipeline example:

### When to quarantineDirect link to heading(when-to-quarantine)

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

### How quarantine worksDirect link to heading(how-quarantine-works)

Original Result

With Quarantine

Pipeline Impact

FAIL

PASS \(ignored\)

Does not block

PASS

No change

SKIP

The test still executes, you will see if it passes or fails, but failures are ignored for pipeline status.

### Quarantine a testDirect link to heading(quarantine-a-test)

Use the `set` command with the `--quarantine=true` flag to quarantine a test:

**REPOSITORY URL FORMAT**

The `.git` suffix is optional. If omitted, it will be appended automatically.

**WHEN TO USE SUITE NAME**

Use the `--suite-name` parameter when your JUnit XML reports include a test suite structure, and you need to uniquely identify a test within a specific suite. This is helpful when the same test name appears in multiple suites.

**ENDPOINT VARIES BY INSTANCE**

The `--endpoint` value is based on your Harness instance domain: `https://<your-instance>/gateway/ti-service/`

For example, if you access Harness at `https://your-instance.harness.io`, use `https://your-instance.harness.io/gateway/ti-service/`.

### Required parameters for setDirect link to heading(required-parameters-for-set)

The `set` command requires the following parameters:
- `--account-id`: Your Harness account ID
- `--repo`: Repository URL \(with or without `.git` suffix\)
- `--endpoint`: TI service endpoint URL
- `--api-key`: Your Personal Access Token \(PAT\) starting with `pat.`
- `--class-name`: Test class name \(must match the class name in your JUnit XML report\)
- `--test-name`: Test method name \(must match the test name in your JUnit XML report\)
- `--quarantine`: Set to `true` to quarantine, `false` to remove from quarantine, or `unmark` to remove the marking entirely

### Optional parameters for setDirect link to heading(optional-parameters-for-set)

The `set` command also accepts the following optional parameters:
- `--suite-name`: Test suite name \(if the test belongs to a specific suite in your JUnit XML report\)
- `--org-id`: Organization ID \(if scoped to an organization\)
- `--project-id`: Project ID \(if scoped to a project\)

### View quarantined testsDirect link to heading(view-quarantined-tests)

### Required parameters for getDirect link to heading(required-parameters-for-get)

The `get` command requires the following parameters:
- `--account-id`: Your Harness account ID
- `--repo`: Repository URL \(with or without `.git` suffix\)
- `--endpoint`: TI service endpoint URL
- `--api-key`: Your Personal Access Token \(PAT\) starting with `pat.`

### Optional parameters for getDirect link to heading(optional-parameters-for-get)

The `get` command also accepts the following optional parameters:
- `--org-id`: Organization ID \(filters results to a specific organization\)
- `--project-id`: Project ID \(filters results to a specific project\)

Example output:

### Remove from quarantineDirect link to heading(remove-from-quarantine)

After fixing the test, use the `set` command with `--quarantine=false`:
* * *

### Advanced: set multiple test statusesDirect link to heading(advanced-set-multiple-test-statuses)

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

### Automate with policiesDirect link to heading(automate-with-policies)

Instead of manually quarantining tests, use [policies](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-policies.md) to automate:

This automatically quarantines any test that fails in the current pipeline execution.

### Best practicesDirect link to heading(best-practices)

Practice

Why

Create a tracking issue

Every quarantined test needs an owner

Set a deadline

Quarantine should be temporary \(7 days max\)

Review weekly

Prevent accumulation of quarantined tests

Fix the root cause

Do not just quarantine, investigate and fix

## TroubleshootingDirect link to heading(troubleshooting)

A step fails unexpectedly

Contact [Harness Support](mailto:support@harness.io).

## Next stepsDirect link to heading(next-steps)
- Go to [Test Policies](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-policies.md) to automate quarantine decisions.
- Go to [Flaky Test Detection](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-flaky-tests.md) to identify quarantine candidates.

| [Previous Flaky Test Detection](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-flaky-tests.md) | [Next Test Policies](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-policies.md) |

Last updated 5 days ago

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