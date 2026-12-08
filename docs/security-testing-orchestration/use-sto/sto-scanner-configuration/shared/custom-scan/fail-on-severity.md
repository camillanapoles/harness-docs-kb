---
title: "fail-on-severity"
path: /security-testing-orchestration/use-sto/sto-scanner-configuration/shared/custom-scan/fail-on-severity.md
depth: 5
in_degree: 1
out_degree: 3
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

If the scan finds any vulnerability with the specified [severity level](../../../../../security-testing-orchestration/new-to-sto/key-concepts/severities.md) or higher, the pipeline fails automatically. `NONE` means do not fail on severity.

For more information, go to:
- [STO workflows for blocking builds and PRs](../../../../../security-testing-orchestration/troubleshooting-and-resources/sto-use-cases/stop-builds-based-on-scan-results/stop-pipelines-overview.md).
- [Exemptions to override Fail on Severity thresholds for specific issues in STO](../../../../../security-testing-orchestration/use-sto/sto-exempt-issues/exemption-workflows.md)

**Key**

```
fail_on_severity
```
**Value**

```
CRITICAL
```
```
MEDIUM
```
```
LOW
```
```
INFO
```
```
NONE
```
Last updated 1 month ago

Was this helpful?