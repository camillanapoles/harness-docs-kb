---
title: "fail-on-severity"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/shared/step-palette/all/fail-on-severity.md
depth: 9
in_degree: 1
out_degree: 1
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Every STO scan step has a **Fail on Severity** setting. If the scan finds any vulnerability with the specified [severity level](../../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/severities.md) or higher, the pipeline fails automatically. You can specify one of the following:
- `CRITICAL`
- `HIGH`
- `MEDIUM`
- `LOW`
- `INFO`
- `NONE` — Do not fail on severity

The YAML definition looks like this: `fail_on_severity : critical # | high | medium | low | info | none`

Last updated 1 month ago

Was this helpful?