---
title: "secret-detection"
path: /security-testing-orchestration/~/changes/5/use-sto/set-up-sto-scans/secret-detection.md
depth: 6
in_degree: 3
out_degree: 19
images_b64: 0
---
### Set up Secret Detection with Harness STODirect link to heading(set-up-secret-detection-with-harness-sto)

You can configure secret detection in Harness STO using the supported scanners:
<details>
<summary>Menu</summary>

- [**Gitleaks**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/gitleaks-scanner-reference.md) – You can either set up Gitleaks manually or use the [Built-in Scanner](../../../../../../security-testing-orchestration/~/changes/5/use-sto/set-up-sto-scans/built-in-scanners.md) approach, which provides a pre-configured setup for running Gitleaks without additional configuration. Because Gitleaks is open source, running it within Harness STO does not require a paid license. If you choose the Built-in Scanner, STO automatically handles the setup, allowing you to run Secret Detection without manual configuration.
- The following scanners automatically detect secrets in the code repository when used for **SAST** or **SCA**. These findings are categorized under the **Secret** issue type in the scan results. If your pipeline includes any of these scanners, they are already scanning for secrets in your code repository:
 - [**Harness Code**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/harness-security-scanners/sast.md)
 - [**Aqua Trivy**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/trivy/aqua-trivy-scanner-reference.md)
 - [**Checkmarx**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/checkmarx/checkmarx-scanner-reference.md)
 - [**Checkmarx One**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/checkmarx/checkmarxone-scanner-reference.md)
 - [**Fossa**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/fossa-scanner-reference.md)
 - [**Semgrep**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/semgrep/sast-scan-semgrep.md)
 - [**Snyk**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/snyk/snyk-scanner-reference.md)
 - [**SonarQube**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/sonarqube-sonar-scanner-reference.md)
 - [**Wiz**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/wiz/repo-scans-with-wiz.md)

</details>


If you need to use a different scanner for Secret Detection, you can explore additional [scanners](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md) that are compatible with the [Custom Scan step](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md). If the Custom Scan step does not support the scanner you need, you can use the [Custom Ingestion](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-ingest-reference.md) step to ingest and process your scan results.

### Next stepsDirect link to heading(next-steps)

After running a security scan, you can take the following actions:
- **View Scan Results**: See the security scan results in the pipeline execution. [View scan results](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-security-issues/view-scan-results.md).
- **Remediate Issues with AI**: Use AI-based suggestions to fix identified vulnerabilities. [Use AI to fix security issues](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-remediate-issues/ai-based-remediations.md).
- **Create Jira Tickets**: Create Jira tickets for detected security issues directly from the UI. [Create Jira Tickets](../../../../../../security-testing-orchestration/~/changes/5/use-sto/jira-integrations.md).
- **Exempt issues**: Manage and exempt specific issues based on requirements. [Exemption workflows](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-exempt-issues/exemption-workflows.md)
- **Enforce Policies**: Apply OPA policies for control and governance. [Enforce OPA policies](../../../../../../security-testing-orchestration/~/changes/5/use-sto/enforce-sto-policies-for-governance/enforce-opa-policies.md).

| [Previous Static Application Security Testing - SAST](../../../../../../security-testing-orchestration/~/changes/5/use-sto/set-up-sto-scans/static-application-security-testing.md) | [Next Software Composition Analysis - SCA](../../../../../../security-testing-orchestration/~/changes/5/use-sto/set-up-sto-scans/software-composition-analysis.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Secret Detection is a security testing practice that scans code repositories for exposed credentials, API keys, tokens, and other sensitive information. Detecting and addressing exposed secrets early helps prevent unauthorized access and security breaches.

With Harness Security Testing Orchestration \(STO\), you can perform Secret Detection using supported scanners and STO applies its security orchestration features, such as results normalization, deduplication, and formatting findings into actionable insights.