---
title: "exemptions"
path: /security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/exemptions.md
depth: 6
in_degree: 2
out_degree: 4
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You can set up an STO step to fail if a scan detects vulnerabilities that match the failure criteria specified for that step. You can also create exemptions for specific vulnerabilities to allow the pipeline to proceed even if they are detected. Request exemptions for individual issues, selected occurrences, or multiple issues at once from the **Vulnerabilities** tab.

STO supports two methods for specifying failure criteria:
- [Fail on Severity](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/fail-pipelines-by-severity.md) Every scan step has a Fail on Severity setting that fails the step if the scan detects any issues with the specified severity or higher.
- [OPA policies](../../../../../../security-testing-orchestration/~/changes/5/use-sto/enforce-sto-policies-for-governance/create-opa-policies.md) You can use Harness Policy as Code to write and enforce policies based on severity, reference ID, title, CVE age, STO output variables, and number of occurrences.

For a full workflow description, go to [Exemptions to override STO failure policies](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-exempt-issues/exemption-workflows.md).

| [Previous Fail pipelines based on scan results](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/fail-pipelines-by-severity.md) | [Next STO scan modes](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/sto-workflows-overview.md) |

Last updated 1 month ago

Was this helpful?