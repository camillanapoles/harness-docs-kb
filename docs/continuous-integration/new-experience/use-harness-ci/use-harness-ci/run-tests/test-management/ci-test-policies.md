---
title: "1. Create policy file"
path: /continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-policies.md
depth: 6
in_degree: 4
out_degree: 6
images_b64: 0
---
# 1. Create policy file
cat > policies.json << 'EOF'
[
{
"when": ["test failed"],
"action": ["mark quarantine"]
}
]
EOF

# 2. Apply to repository
hcli test-management policy set \

--account-id="$HARNESS_ACCOUNT_ID" \

--org-id="$HARNESS_ORG_ID" \

--project-id="$HARNESS_PROJECT_ID" \

--repo="<URL_for_your_repo>" \

--endpoint="https://<your-instance>/gateway/ti-service/" \

--file=policies.json
```
```
[
{
"when": ["condition"],
"action": ["action"]
}
]
```
```
[
{
"when": ["test failed"],
"action": ["mark quarantine"]
}
]
```
```
[
{
"when": ["test is slow"],
"action": ["mark flaky"]
}
]
```
```
[
{
"when": ["test is flaky", "test failed"],
"action": ["mark quarantine"]
}
]
```
```php
hcli test-management policy get \

--api-key="$HARNESS_PAT"
```
```
Found 1 policy(ies):
[
{
"when": ["test failed"],
"action": ["mark quarantine"]
}
]
```
```
# Add a new policy to existing ones
cat > policies.json << 'EOF'
[
{
"when": ["test failed"],
"action": ["mark quarantine"]
},
{
"when": ["test is slow"],
"action": ["mark flaky"]
}
]
EOF

```
echo '[]' | hcli test-management policy set \

 --file=-
```bash
--repo="$DRONE_GIT_HTTP_URL" \

--endpoint="$HARNESS_TI_SERVICE_ENDPOINT" \

--api-key="<+secrets.getValue('harness_pat')>"
```
```bash
hcli test-management policy set \

--account-id="px7xd_BFRCi-pfWPYXVjvw" \

--org-id="default" \

--project-id="my-project" \

--repo="https://github.com/my-org/my-repo" \

--api-key="pat.ACCOUNT_ID.RANDOM_STRING.TOKEN_VALUE" \

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

**PREREQUISITES**

Test Policies require the feature flag `TI_POLICY_EVALUATION_ENABLED` to be enabled on your account.

Contact [Harness Support](mailto:support@harness.io) to enable the feature flag.

Policies automate test management. Configure rules once, and Harness evaluates with every pipeline execution, automatically marking flaky tests or quarantining failures without manual intervention.

**WHO MANAGES POLICIES?**

Policies are typically configured by **platform engineers or QA leads**—not individual developers. This separation ensures quality gates cannot be bypassed. Administrators run policy commands locally or from a secure pipeline, while developers simply run their tests.

## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to create and apply test policies using the hcli tool
- How to configure conditions and actions for automated test management
- How to view, update, and clear existing policies
- How to run hcli policy commands in Harness pipelines and locally

## Before you beginDirect link to heading(before-you-begin)
- **Harness account access**: Account, organization, and project IDs.
- **Personal Access Token \(PAT\)**: Required for API authentication. Go to [Manage API keys](../../../../../../harness-platform/new-experience/harness-platform-resources/automation/api/add-and-manage-api-keys.md) to create a PAT.
- **hcli installed**: Harness CLI tool must be available in your environment. Go to [Install and configure Harness CLI](https://app.gitbook.com/s/iHCl4N3pQkjhOYjQoOs7/harness-cli/cli/install) to download hcli for your operating system and architecture.

### Quick StartDirect link to heading(quick-start)

Create a policy that auto-quarantines any failing test:

**REPOSITORY URL FORMAT**

The `.git` suffix is optional. If omitted, it will be appended automatically.

**ENDPOINT VARIES BY INSTANCE**

The `--endpoint` value is based on your Harness instance domain: `https://<your-instance>/gateway/ti-service/`

For example, if you access Harness at `https://your-instance.harness.io`, use `https://your-instance.harness.io/gateway/ti-service/`.

### Policy FormatDirect link to heading(policy-format)

Field

Description

`when`

Array of conditions \(all must match—AND logic\)

`action`

Array of actions to execute when conditions match

You can define up to **10 policies** per repository.

### Available ConditionsDirect link to heading(available-conditions)

Condition

Scope

`test failed`

Current execution

Test failed in this pipeline run

`test is flaky`

Historical

Test was previously detected as flaky

`test is slow`

Test execution time exceeded threshold

### Available ActionsDirect link to heading(available-actions)

Effect

`mark flaky`

Force test as flaky \(overrides auto-detection\)

`unmark flaky`

Clear any manual override—let auto-detection decide flaky status

`mark unflaky`

Force test as stable—ignores auto-detection even if test behavior is inconsistent

`mark quarantine`

Quarantine the test—failures won't block pipeline

`unmark quarantine`

Remove from quarantine

**FLAKY STATUS IS TRI-STATE**

A test's flaky status has three possible values:
- **true** \(flaky\): Set by `mark flaky` or auto-detection
- **false** \(stable\): Set by `mark unflaky`—overrides detection
- **unset** \(auto\): Set by `unmark flaky`—lets detection decide

### Policy ExamplesDirect link to heading(policy-examples)

### Auto-quarantine failing testsDirect link to heading(auto-quarantine-failing-tests)

Immediately quarantine any test that fails:

### Mark slow tests as flakyDirect link to heading(mark-slow-tests-as-flaky)

Flag tests with timing issues:

### Quarantine flaky failuresDirect link to heading(quarantine-flaky-failures)

Only quarantine tests that are already flaky AND fail:

**POLICY ORDER MATTERS**

Policies are evaluated in order. Place quarantine rules before flaky rules when combining conditions. If a test is marked flaky by an earlier policy, a later policy checking `test is flaky` will match.

### View Current PoliciesDirect link to heading(view-current-policies)

### Required parametersDirect link to heading(required-parameters)
- `--account-id`: Your Harness account ID
- `--repo`: Repository URL \(with or without `.git` suffix\)
- `--endpoint`: TI service endpoint URL
- `--api-key`: Your Personal Access Token \(PAT\) starting with `pat.`

### Optional parametersDirect link to heading(optional-parameters)
- `--org-id`: Organization ID \(filters policies to a specific organization\)
- `--project-id`: Project ID \(filters policies to a specific project\)

Example output:

### Update PoliciesDirect link to heading(update-policies)

`policy set` **replaces all policies**. Always include every policy you want active:

### Clear All PoliciesDirect link to heading(clear-all-policies)

### Running hcli Locally vs In PipelinesDirect link to heading(running-hcli-locally-vs-in-pipelines)

### In Harness pipelinesDirect link to heading(in-harness-pipelines)

Most environment variables are automatically available:

**ENDPOINT CONFIGURATION**

The `HARNESS_TI_SERVICE_ENDPOINT` environment variable is automatically configured based on your cluster. For self-managed installations or custom endpoints, go to to understand endpoint configuration.

**STORE PAT AS A SECRET**

Store your Personal Access Token in Harness Secrets Manager and reference it using the expression syntax shown above. Never hardcode tokens in pipeline YAML.

### Running locally \(administrators\)Direct link to heading(running-locally-administrators)

You must provide all parameters explicitly:

### CLI ReferenceDirect link to heading(cli-reference)

### policy setDirect link to heading(policy-set)

Parameter

Required

`--account-id`

Yes

Harness account ID

`--org-id`

Organization ID

`--project-id`

`--repo`

Repository URL \(`.git` suffix optional, auto-appended\)

`--endpoint`

TI service endpoint URL

`--api-key`

Personal Access Token \(PAT\) starting with `pat.`

Path to JSON file \(use `-` for stdin\)

### policy getDirect link to heading(policy-get)

No

Organization ID \(filters results to specific org\)

Project ID \(filters results to specific project\)

### Best PracticesDirect link to heading(best-practices)

Practice

Why

Version control your policies

Track changes, enable code review

Start conservative

Begin with lenient policies, tighten as needed

Review policy effects weekly

Ensure policies are not over-quarantining

Document policy rationale

Help future admins understand intent

## TroubleshootingDirect link to heading(troubleshooting)

Policies not being applied to test runs

Verify that the `TI_POLICY_EVALUATION_ENABLED` feature flag is enabled on your account. Contact [Harness Support](mailto:support@harness.io) to enable it.

Tests not being quarantined by policy

Confirm that test results are being uploaded via `hcli test-reports upload` before policy evaluation runs. Go to [Upload Test Results](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-reports.md) for setup details.

## Next stepsDirect link to heading(next-steps)
- Go to [Test quarantine](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-quarantine.md) to view quarantined tests affected by policies.
- Go to [Flaky test detection](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-flaky-tests.md) to view flaky tests detected by the system.
- Go to [Test management overview](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-management-overview.md) to learn about all test management features.

| [Previous Test Quarantine](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-quarantine.md) | [Next Format test reports](../../../../../../continuous-integration/new-experience/use-harness-ci/use-harness-ci/run-tests/test-report-ref.md) |

Last updated 1 month ago

Was this helpful?
```