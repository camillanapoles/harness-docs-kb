---
title: "opa-evaluations-retention"
path: /harness-ai/use-harness-platform/governance/policy-as-code/opa-evaluations-retention.md
depth: 4
in_degree: 4
out_degree: 4
images_b64: 0
---
### Default retention periodDirect link to heading(default-retention-period)

The default retention period for OPA evaluations is 6 months. After this period, Harness automatically removes evaluation data from your account.

### Retention period alignment with pipeline dataDirect link to heading(retention-period-alignment-with-pipeline-data)

If your account has a pipeline data retention policy that exceeds 6 months, your Policy as Code evaluations retention period automatically aligns with your existing pipeline data retention window.

Go to [Data retention](../../../../harness-ai/use-harness-platform/references/data-retention.md) to review Harness data retention policies across products.

### What happens when evaluations expireDirect link to heading(what-happens-when-evaluations-expire)

When the retention period expires, the following occurs:
- You can no longer view evaluation results in the Harness UI for evaluations older than the retention window.
- You can no longer download evaluation data that occurred beyond the retention period.
- Harness automatically removes expired evaluations from your account.

### Download evaluations for complianceDirect link to heading(download-evaluations-for-compliance)

If you need to retain evaluation data beyond the default period for compliance or audit purposes, download your evaluation data regularly before it expires.

To download evaluation data:
1. In Harness, go to the policy evaluation results you want to download.
2. Download the evaluation data through the Harness UI.
3. Schedule regular downloads \(at least once every 6 months\) to maintain historical records.

### How evaluation data is storedDirect link to heading(how-evaluation-data-is-stored)

Harness stores policy evaluation data in two locations to optimize database performance and support larger policy inputs:
- **Evaluation input:** The JSON of the entity being evaluated \(pipeline YAML, Terraform plans, etc.\).
- **Evaluation results and metadata:** Stored in the database. This includes policy evaluation outcomes, status information, account ID, organization, project, and timestamps.

The input is a field within the evaluation data. For larger evaluations it is not returned inline in the standard API responses \(find, find-by-ids, list\) and is instead delivered through the input signed-URL API.

**FEATURE FLAG**

`PIPE_OPA_STRIP_LARGE_OUTPUT_FROM_POSTGRES`: When enabled, Harness replaces any policy output larger than half the evaluation input size with a small placeholder recording the removed output's size. This is a safety check to prevent oversized policy outputs from bloating evaluation storage. Policy status, deny messages, severity, and error details are not affected.

#### Why input is stored separatelyDirect link to heading(why-input-is-stored-separately)

Evaluation inputs can be very large \(10 KB to 30\+ MB for infrastructure-as-code modules\). To support larger inputs without impacting database performance, we have offloaded the input to the new API.

#### Accessing evaluation inputDirect link to heading(accessing-evaluation-input)

When you view evaluation results in the Harness UI, Harness automatically retrieves the input when needed. If you use the Harness API to retrieve evaluations, for some evaluations the input is included inline in `evaluation_data.input`. If the field is null, call the new API:

This endpoint returns a signed URL that you can use to download the input JSON directly from cloud storage. The validity of the URL comes in the Expires field.

### Contact supportDirect link to heading(contact-support)

For questions about data retention policies or to request a custom retention period, contact [Harness Support](mailto:support@harness.io).

### Next stepsDirect link to heading(next-steps)

Continue exploring Policy as Code governance and related data retention settings.
- Go to [Harness Policy as Code overview](../../../../harness-ai/use-harness-platform/governance/policy-as-code/harness-governance-overview.md) to review how policies and policy sets are evaluated.
- Go to [Data retention](../../../../harness-ai/use-harness-platform/references/data-retention.md) to review retention policies across other Harness modules.
- Go to [Policy as Code FAQs](../../../../harness-ai/use-harness-platform/governance/policy-as-code/policy-as-code-faqs.md) to find answers to common questions.

| [Previous Policy samples](../../../../harness-ai/use-harness-platform/governance/policy-as-code/sample-policy-use-case.md) | [Next Policy as Code FAQs](../../../../harness-ai/use-harness-platform/governance/policy-as-code/policy-as-code-faqs.md) |

Last updated 1 month ago

Was this helpful?
```
GET /api/v1/evaluations/evaluation-input-signed-url/{evaluation_id}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness retains Policy as Code \(OPA\) evaluation data for a default period of 6 months. This applies to all policy evaluations performed by the Harness OPA server across pipelines, templates, feature flags, and other entities.