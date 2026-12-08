---
title: "use-scanner-provided-severity"
path: /security-testing-orchestration/~/changes/5/use-sto/harness-security-scanners/shared/use-scanner-provided-severity.md
depth: 7
in_degree: 1
out_degree: 0
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This option allows you to configure the step to use the severity reported directly by the scanner. By default, STO assigns severity based on numeric scores \(such as CVSS\). When this option is enabled, STO bypasses its internal severity mapping and uses the severity levels reported by the scanner \(e.g., Critical, High, Medium, Low\).

To enable this behavior, check the **Use Raw Scanner Severity** field \(recommended\), or add `ingest_tool_severity: true` setting in the **Settings** section.

Last updated 1 month ago

Was this helpful?