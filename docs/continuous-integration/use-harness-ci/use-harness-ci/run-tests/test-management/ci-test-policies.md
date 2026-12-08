---
title: "1. Create policy file <a href=\"#1-create-policy-file\" id=\"1-create-policy-file\"></a>"
path: /continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-policies.md
depth: 5
in_degree: 4
out_degree: 4
images_b64: 0
---
# 1. Create policy file <a href="#1-create-policy-file" id="1-create-policy-file"></a>
cat > policies.json << 'EOF'
[
{
"when": ["test failed"],
"action": ["mark quarantine"]
}
]
EOF

# 2. Apply to repository <a href="#2-apply-to-repository" id="2-apply-to-repository"></a>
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
```html
# Add a new policy to existing ones <a href="#add-a-new-policy-to-existing-ones" id="add-a-new-policy-to-existing-ones"></a>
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

## What you will learn from this topicDirect link to heading(what-you-will-learn-from-this-topic)
- How to configure automated test policies using the Harness CLI
- How to define conditions and actions for policy rules
- How to view, update, and clear policies for a repository
- How to run policy commands in Harness pipelines and locally

## Before you beginDirect link to heading(before-you-begin)
- **Harness account**: You need your account, organization, and project IDs.
- **Personal Access Token \(PAT\)**: Required for API authentication. Go to [Manage API keys](../../../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) to create a PAT.
- **hcli installed**: The Harness CLI must be available in your environment. Go to [Install and configure Harness CLI](https://app.gitbook.com/s/3F2TpHXhur2QtQnORSM9/use-harness-platform/automation/cli/install) to download it.

**PREREQUISITES**

Test Policies require the feature flag `TI_POLICY_EVALUATION_ENABLED` to be enabled on your account.

Contact [Harness Support](mailto:support@harness.io) to enable the feature flag.

## Test policiesDirect link to heading(test-policies)

Policies automate test management. Configure rules once, and Harness evaluates with every pipeline execution, automatically marking flaky tests or quarantining failures without manual intervention.

**WHO MANAGES POLICIES?**

Policies are typically configured by **platform engineers or QA leads**, not individual developers. This separation ensures quality gates cannot be bypassed. Administrators run policy commands locally or from a secure pipeline, while developers simply run their tests.
* * *

### PrerequisitesDirect link to heading(prerequisites)

Before using test policy commands, ensure you have:
- **Harness account access:** Account, organization, and project IDs.
- **Personal Access Token \(PAT\):** Required for API authentication. Go to [Manage API keys](../../../../../harness-platform/use-harness-platform/automation/api/add-and-manage-api-keys.md) to create a PAT.
- **hcli installed:** Harness CLI tool must be available in your environment. Go to [Install and configure Harness CLI](https://app.gitbook.com/s/3F2TpHXhur2QtQnORSM9/use-harness-platform/automation/cli/install) to download hcli for your operating system and architecture.
* * *

### Quick startDirect link to heading(quick-start)

Create a policy that auto-quarantines any failing test:

**REPOSITORY URL FORMAT**

The `.git` suffix is optional. If omitted, it will be appended automatically.

**ENDPOINT VARIES BY INSTANCE**

The `--endpoint` value is based on your Harness instance domain: `https://<your-instance>/gateway/ti-service/`

For example, if you access Harness at `https://your-instance.harness.io`, use `https://your-instance.harness.io/gateway/ti-service/`.

### Policy formatDirect link to heading(policy-format)

Field

Description

`when`

Array of conditions \(all must match, AND logic\)

`action`

Array of actions to execute when conditions match

You can define up to **10 policies** per repository.

### Available conditionsDirect link to heading(available-conditions)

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

### Available actionsDirect link to heading(available-actions)

Effect

`mark flaky`

Force test as flaky \(overrides auto-detection\)

`unmark flaky`

Clear any manual override; let auto-detection decide flaky status

`mark unflaky`

Force test as stable; ignores auto-detection even if test behavior is inconsistent

`mark quarantine`

Quarantine the test; failures will not block pipeline

`unmark quarantine`

Remove from quarantine

**FLAKY STATUS IS TRI-STATE**

A test's flaky status has three possible values:
- **true** \(flaky\): Set by `mark flaky` or auto-detection
- **false** \(stable\): Set by `mark unflaky`, overrides detection
- **unset** \(auto\): Set by `unmark flaky`, lets detection decide

### Policy examplesDirect link to heading(policy-examples)

### Auto-quarantine failing testsDirect link to heading(auto-quarantine-failing-tests)

Immediately quarantine any test that fails:

### Mark slow tests as flakyDirect link to heading(mark-slow-tests-as-flaky)

Flag tests with timing issues:

### Quarantine flaky failuresDirect link to heading(quarantine-flaky-failures)

Only quarantine tests that are already flaky AND fail:

**POLICY ORDER MATTERS**

Policies are evaluated in order. Place quarantine rules before flaky rules when combining conditions. If a test is marked flaky by an earlier policy, a later policy checking `test is flaky` will match.

### View current policiesDirect link to heading(view-current-policies)

**Required Parameters**
- `--account-id`: Your Harness account ID
- `--repo`: Repository URL \(with or without `.git` suffix\)
- `--endpoint`: TI service endpoint URL
- `--api-key`: Your Personal Access Token \(PAT\) starting with `pat.`

**Optional Parameters**
- `--org-id`: Organization ID \(filters policies to a specific organization\)
- `--project-id`: Project ID \(filters policies to a specific project\)

Example output:

### Update policiesDirect link to heading(update-policies)

`policy set` **replaces all policies**. Always include every policy you want active:

### Clear all policiesDirect link to heading(clear-all-policies)

### Run hcli locally versus in pipelinesDirect link to heading(running-hcli-locally-vs-in-pipelines)

### In Harness pipelinesDirect link to heading(in-harness-pipelines)

Most environment variables are automatically available:

**ENDPOINT CONFIGURATION**

The `HARNESS_TI_SERVICE_ENDPOINT` environment variable is automatically configured based on your cluster. For self-managed installations or custom endpoints, go to to understand endpoint configuration.

**STORE PAT AS A SECRET**

Store your Personal Access Token in Harness Secrets Manager and reference it using the expression syntax shown above. Never hardcode tokens in pipeline YAML.

### Run policy commands locally \(administrators\)Direct link to heading(running-locally-administrators)

You must provide all parameters explicitly:

### CLI referenceDirect link to heading(cli-reference)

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

### Best practicesDirect link to heading(best-practices)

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

Policies are not matching in the expected order

Policies are evaluated in order. Place quarantine rules before flaky rules when combining conditions. Go to to see recommended patterns.

## Next stepsDirect link to heading(next-steps)
- Go to [Test Quarantine](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-quarantine.md) to view tests affected by policies.
- Go to [Flaky Test Detection](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-flaky-tests.md) to view flaky tests detected by the system.

| [Previous Test Quarantine](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-management/ci-test-quarantine.md) | [Next Format test reports](../../../../../continuous-integration/use-harness-ci/use-harness-ci/run-tests/test-report-ref.md) |

Last updated 5 days ago

Was this helpful?
```