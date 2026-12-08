---
title: "ci-flaky-tests"
path: /continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-flaky-tests.md
depth: 5
in_degree: 5
out_degree: 3
images_b64: 0
---
## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How flaky tests are detected automatically in Harness CI
- How to view flaky tests in the Harness UI and via CLI
- How to manually mark a test as flaky or stable
- How to automate flaky test management with policies

## Before you beginDirect link to heading(before-you-begin)
- **Feature flag**: Flaky Test Detection requires the feature flag `TI_POLICY_EVALUATION_ENABLED`. Contact [Harness Support](mailto:support@harness.io) to enable it.

**PREREQUISITES**

Flaky Test Detection requires the feature flag `TI_POLICY_EVALUATION_ENABLED` to be enabled on your account.

Contact [Harness Support](mailto:support@harness.io) to enable the feature flag.

## Flaky test detectionDirect link to heading(flaky-test-detection)

A flaky test is one that passes and fails inconsistently - without any code changes. Harness automatically detects these tests and marks them with a **FLAKY** badge so your team knows which tests are unreliable.

### How detection worksDirect link to heading(how-detection-works)

Harness automatically detects flaky tests by analyzing test results across pipeline executions. A test is identified by its **suite name \+ class name \+ repository \+ test name**.

### Detection criteriaDirect link to heading(detection-criteria)

A test is marked flaky when **both conditions** are met:
1. **Same-commit inconsistency**: The test has both **passed AND failed** on the same commit
2. **Within the observation window**: The inconsistency occurred within the last **14 days**

**Example:** If a build for commit `abc123` ran twice - once where test passed and once where it failed - the test is marked flaky.

**WHY 14 DAYS?**

The 14-day window defines how far back Harness looks when detecting flaky tests. Test behavior older than 14 days is ignored. This ensures flaky detection reflects recent, relevant behavior, not issues that were fixed weeks ago.

### Auto-RecoveryDirect link to heading(auto-recovery)

Flaky status is automatically cleared in two ways:
1. **5 consecutive passes**: After 5 successful runs with no flaky occurrences, the status clears immediately
2. **Time expiry**: If no same-commit inconsistency occurs for 14 days, the flaky status naturally expires

### Detection parametersDirect link to heading(detection-parameters)

Parameter

Value

Observation window

14 days

Flaky trigger

Pass \+ fail on same commit

Auto-recovery

5 consecutive passes

Scope

Per repository

### View flaky testsDirect link to heading(view-flaky-tests)

### In the Harness UIDirect link to heading(in-the-harness-ui)

Complete the following steps to view flaky tests in the UI:
1. Open your pipeline execution
2. Click the **Tests** tab
3. Look for the **FLAKY** badge next to test names
4. Use **Filter → Flaky** to show only flaky tests

### Via CLIDirect link to heading(via-cli)

List all flaky tests for a repository:

Example output:

### Manually mark a testDirect link to heading(manually-mark-a-test)

Sometimes you know a test is flaky before automatic detection catches it. Mark it manually:

### Options for manual markingDirect link to heading(marking-options)

`--marking` value

Effect

`true`

Force mark as flaky \(overrides auto-detection\)

`false`

Force mark as stable \(overrides auto-detection\)

`unset`

Remove manual marking, let auto-detection decide

### Flaky vs quarantineDirect link to heading(flaky-vs-quarantine)

Flaky

Quarantine

**Test runs?**

Yes

**Failure blocks pipeline?**

Yes \(unless quarantined\)

No

**Purpose**

Track unreliable tests

Unblock deployments

**Recovery**

Automatic \(5 passes\)

Manual removal or automatic via policies

A test can be both flaky AND quarantined. When quarantined, the flaky test runs but does not block the pipeline.

### Common causes of flaky testsDirect link to heading(common-causes-of-flaky-tests)

Cause

Example

Fix

**Race conditions**

Test depends on thread timing

Add synchronization or waits

**External services**

Test calls real APIs

Mock external dependencies

**Shared state**

Tests do not clean up after themselves

Isolate test data

**Time sensitivity**

Test checks "now" vs. expected time

Use fixed test clocks

**Resource contention**

Tests compete for ports/files

Use unique resources per test

### Automate with policiesDirect link to heading(automate-with-policies)

Instead of manually managing flaky tests, use [policies](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-policies.md) to automate quarantine:

This policy automatically quarantines any flaky test that fails, preventing it from blocking your pipeline while still tracking its status.

## TroubleshootingDirect link to heading(troubleshooting)

A step fails unexpectedly

Contact [Harness Support](mailto:support@harness.io).

## Next stepsDirect link to heading(next-steps)
- Go to [Test Quarantine](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-quarantine.md) to unblock deployments by quarantining flaky tests.
- Go to [Test Policies](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-policies.md) to automate test management decisions.

| [Previous Upload Test Results](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-reports.md) | [Next Test Quarantine](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-quarantine.md) |

Last updated 1 month ago

Was this helpful?
```bash
hcli test-management flaky get \

 --account-id="$HARNESS_ACCOUNT_ID" \

 --repo="https://github.com/your-org/your-repo.git" \

 --api-key="$HARNESS_API_KEY" \

 --endpoint="https://app.harness.io/gateway/ti-service"
```
```
Found 6 flaky test(s):
 - com.example.PaymentTest::testRefundTimeout
 - com.example.ApiTest::testWebhookRetry
 - tests.integration.test_api::test_concurrent_requests
```
```bash
hcli test-management flaky set \

 --class-name="com.example.PaymentTest" \

 --test-name="testRefundTimeout" \

 --marking=true
```
```
[
 {
  "when": ["test is flaky", "test failed"],
  "action": ["mark quarantine"]
 }
]
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.