---
title: "fail-pipelines-by-severity"
path: /security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/fail-pipelines-by-severity.md
depth: 6
in_degree: 10
out_degree: 5
images_b64: 0
---
### Basic workflow to fail pipelines by severity in STODirect link to heading(basic-workflow-to-fail-pipelines-by-severity-in-sto)

Every STO scan step has a **Fail on Severity** setting. If the scan finds any vulnerability with the specified [severity level](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/severities.md) or higher, the pipeline fails automatically. You can specify one of the following:
- `CRITICAL`
- `HIGH`
- `MEDIUM`
- `LOW`
- `INFO`
- `NONE` — Do not fail on severity

The YAML definition looks like this: `fail_on_severity : critical # | high | medium | low | info | none`

### Use Policy as Code to fail pipelines and notify users in STODirect link to heading(use-policy-as-code-to-fail-pipelines-and-notify-users-in-sto)

You can implement failure-handling mechanisms using [Harness Policy as Code](../../../../../../harness-platform/use-harness-platform/governance/policy-as-code.md). Using policies to stop pipelines has the following advantages:
- You can define one set of policies based on your organization's requirements and then enforce these policies across all pipelines. This allows for centralized enforcement.
- You can define advanced policies such as "The target can't have any critical or high-severity issues, or any medium-severity issues that aren't in the target's baseline."
- Because the pipeline fails after \(not during\) the scan, you can view the test results in detail after the pipeline fails. You can include the scan results in automatic email or Slack notifications when a target violates specific policies.

For an example workflow, go to [Create OPA policies to stop STO pipelines automatically](../../../../../../security-testing-orchestration/~/changes/5/use-sto/enforce-sto-policies-for-governance/create-opa-policies.md).

| [Previous Scan output variables](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/output-variables.md) | [Next Exemptions for specific issues](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/exemptions.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can set up your pipelines to fail automatically if a scan step detects any issues that meet your failure criteria. This is good practice for all integrated pipelines because it ensures that the pipeline doesn't build and publish updates with serious vulnerabilities.