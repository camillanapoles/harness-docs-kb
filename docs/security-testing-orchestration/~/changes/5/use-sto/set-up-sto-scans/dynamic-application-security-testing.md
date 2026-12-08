---
title: "dynamic-application-security-testing"
path: /security-testing-orchestration/~/changes/5/use-sto/set-up-sto-scans/dynamic-application-security-testing.md
depth: 6
in_degree: 4
out_degree: 18
images_b64: 0
---
### Set up DAST Scanning with Harness STODirect link to heading(set-up-dast-scanning-with-harness-sto)

You can use any of the that perform DAST scanning, or you can leverage the Harness STO [Built-in Scanner workflow](../../../../../../security-testing-orchestration/~/changes/5/use-sto/set-up-sto-scans/built-in-scanners.md). The Built-in Scanner step enables you to set up scans without requiring paid licenses or complex configurations. Currently, the Built-in Scanner uses [Zed Attack Proxy \(ZAP\)](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/zap/dast-scan-zap.md). Alternatively, you can select any of the supported scanners below for detailed configuration steps.

#### Supported Scanners for DASTDirect link to heading(supported-scanners-for-dast)

Below is the list of scanners supported for DAST in Harness STO:
1. [**Burp Suite Enterprise Edition**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/burp-scanner-reference.md)
2. [**Checkmarx One**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/checkmarx/checkmarxone-scanner-reference.md)
3. [**Nikto**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/nikto-scanner-reference.md) *- open-source*
4. [**Nmap**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/nmap-scanner-reference.md) *- open-source*
5. [**Traceable**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/traceable-step-configuration.md)
6. [**Veracode**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/veracode-scanner-reference.md)
7. [**Zap**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/zap/zap-scanner-reference.md) *- open-source*

If the scanner you use for DAST scanning is not listed, you can explore additional [scanners](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md) that are compatible with the [Custom Scan step](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md). If the Custom Scan step does not support the scanner you need, you can use the [Custom Ingestion](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-ingest-reference.md) step to ingest and process your scan results.

### Next stepsDirect link to heading(next-steps)

After running a security scan, you can take the following actions:
- **View Scan Results**: See the security scan results in the pipeline execution. [View scan results](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-security-issues/view-scan-results.md).
- **Remediate Issues with AI**: Use AI-based suggestions to fix identified vulnerabilities. [Use AI to fix security issues](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-remediate-issues/ai-based-remediations.md).
- **Create Jira Tickets**: Create Jira tickets for detected security issues directly from the UI. [Create Jira Tickets](../../../../../../security-testing-orchestration/~/changes/5/use-sto/jira-integrations.md).
- **Exempt issues**: Manage and exempt specific issues based on requirements. [Exemption workflows](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-exempt-issues/exemption-workflows.md)
- **Enforce Policies**: Apply OPA policies for control and governance. [Enforce OPA policies](../../../../../../security-testing-orchestration/~/changes/5/use-sto/enforce-sto-policies-for-governance/enforce-opa-policies.md).

| [Previous Approve Base Image](../../../../../../security-testing-orchestration/~/changes/5/use-sto/set-up-sto-scans/container-scanning/base-image-vulnerabilites/approve-base-image.md) | [Next Infrastructure as Code scanning - IaC](../../../../../../security-testing-orchestration/~/changes/5/use-sto/set-up-sto-scans/infrastructure-as-code-scanning.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Dynamic Application Security Testing \(DAST\) is a security testing practice that identifies vulnerabilities in running applications by simulating real-world attacks. It is an essential part of the security testing process to discover issues that may arise during runtime, such as input validation flaws, authentication errors, and configuration vulnerabilities.

With Harness Security Testing Orchestration \(STO\), you can seamlessly perform DAST using a wide range of . STO enhances the scanning process by normalizing results, deduplicating findings, and formatting them into actionable insights.