---
title: "infrastructure-as-code-scanning"
path: /security-testing-orchestration/~/changes/5/use-sto/set-up-sto-scans/infrastructure-as-code-scanning.md
depth: 6
in_degree: 4
out_degree: 25
images_b64: 0
---
### Set up IaC Scanning with Harness STODirect link to heading(set-up-iac-scanning-with-harness-sto)

You can use any of the that perform IaC scanning. Select any of the scanners below for detailed configuration steps.

#### Supported Scanners for IaCDirect link to heading(supported-scanners-for-iac)

Below is the list of scanners supported for IaC in Harness STO:
<details>
<summary>Menu</summary>

1. [**Clair**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/clair-scanner-reference.md)
2. [**Data Theorem**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/data-theorem-scanner-reference.md)
3. [**Docker Content Trust**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/docker-content-trust-dct-scanner-reference.md)
4. [**Fortify Static Code Analyzer**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/fortify-scanner-reference.md)
5. [**Fortify on Demand**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/fortify-on-demand-scanner-reference.md)
6. [**HCL AppScan**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/hql-appscan-scanner-reference.md)
7. [**Metasploit**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/metasploit-scanner-reference.md) *- open-source*
8. [**Nessus**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/nessus-scanner-reference.md)
9. [**Nexus**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/nexus-scanner-reference.md)
10. [**OpenVAS**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/openvas-scanner-reference.md) *- open-source*
11. [**Qualys Web Application Scanning**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/qualys-web-app-scanner-reference.md)
12. [**Reapsaw**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/reapsaw-scanner-reference.md) - *open-source*
13. [**ScoutSuite**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/scoutsuite-scanner-reference.md) - *open-source*
14. [**Tenable**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/tenable-scanner-reference.md)
15. [**Veracode**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/veracode-scanner-reference.md)
16. [**JFrog Xray**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/xray-scanner-reference.md)

</details>


If the scanner you use for IaC is not listed, you can explore additional [scanners](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md) that are compatible with the [Custom Scan step](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md). If the Custom Scan step does not support the scanner you need, you can use the [Custom Ingestion](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-ingest-reference.md) step to ingest and process your scan results.

### Next stepsDirect link to heading(next-steps)

After running a security scan, you can take the following actions:
- **View Scan Results**: See the security scan results in the pipeline execution. [View scan results](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-security-issues/view-scan-results.md).
- **Remediate Issues with AI**: Use AI-based suggestions to fix identified vulnerabilities. [Use AI to fix security issues](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-remediate-issues/ai-based-remediations.md).
- **Create Jira Tickets**: Create Jira tickets for detected security issues directly from the UI. [Create Jira Tickets](../../../../../../security-testing-orchestration/~/changes/5/use-sto/jira-integrations.md).
- **Exempt issues**: Manage and exempt specific issues based on requirements. [Exemption workflows](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-exempt-issues/exemption-workflows.md)
- **Enforce Policies**: Apply OPA policies for control and governance. [Enforce OPA policies](../../../../../../security-testing-orchestration/~/changes/5/use-sto/enforce-sto-policies-for-governance/enforce-opa-policies.md).

| [Previous Dynamic Application Security Testing - DAST](../../../../../../security-testing-orchestration/~/changes/5/use-sto/set-up-sto-scans/dynamic-application-security-testing.md) | [Next Built-in scanners](../../../../../../security-testing-orchestration/~/changes/5/use-sto/set-up-sto-scans/built-in-scanners.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Infrastructure as Code \(IaC\) scanning is a security testing practice that analyzes IaC configurations to identify misconfigurations, security vulnerabilities, and compliance issues before deployment. By scanning IaC templates such as Terraform, CloudFormation, Kubernetes manifests, and other configuration files, teams can detect security risks early in the development process.

With Harness Security Testing Orchestration \(STO\), you can perform IaC scanning using . STO enhances the scanning process by normalizing results, deduplicating findings, and formatting them into actionable insights.