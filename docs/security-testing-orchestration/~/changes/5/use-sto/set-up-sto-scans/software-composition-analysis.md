---
title: "software-composition-analysis"
path: /security-testing-orchestration/~/changes/5/use-sto/set-up-sto-scans/software-composition-analysis.md
depth: 6
in_degree: 4
out_degree: 19
images_b64: 0
---
### Set up SCA with Harness STODirect link to heading(set-up-sca-with-harness-sto)

You can use any of the that perform SCA scanning, or you can leverage the Harness STO [Built-in Scanner workflow](../../../../../../security-testing-orchestration/~/changes/5/use-sto/set-up-sto-scans/built-in-scanners.md). The Built-in Scanner step enables you to set up scans without requiring paid licenses or complex configurations. Currently, the Built-in Scanner uses [OWASP Dependency Check](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/owasp-scanner-reference.md) and [OSV](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/osv-scanner-reference.md). Alternatively, you can select any of the supported scanners for detailed configuration steps.

#### Supported Scanners for SCADirect link to heading(supported-scanners-for-sca)

Below is the list of supported SCA scanners in Harness STO
<details>
<summary>Menu</summary>

1. [**Harness Container**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/harness-security-scanners/sca.md)
2. [**Aqua Trivy**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/trivy/aqua-trivy-scanner-reference.md) - *open-source*
3. [**Checkmarx**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/checkmarx/checkmarx-scanner-reference.md)
4. [**Checkmarx One**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/checkmarx/checkmarxone-scanner-reference.md)
5. [**GitHub Advanced Security**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/github-advanced-security.md)
6. [**OSV Scanner**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/osv-scanner-reference.md) - *open-source*
7. [**OWASP Dependency-Check**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/owasp-scanner-reference.md) - *open-source*
8. [**Snyk**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/snyk/snyk-code-scanning.md)
9. [**Veracode**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/veracode-scanner-reference.md)
10. [**Wiz**](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/wiz/repo-scans-with-wiz.md)

</details>


If the scanner you use for SCA is not listed, you can explore additional [scanners](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md) that are compatible with the [Custom Scan step](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md). If the Custom Scan step does not support the scanner you need, you can use the [Custom Ingestion](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-ingest-reference.md) step to ingest and process your scan results.

### Next stepsDirect link to heading(next-steps)

After running a security scan, you can take the following actions:
- **View Scan Results**: See the security scan results in the pipeline execution. [View scan results](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-security-issues/view-scan-results.md).
- **Remediate Issues with AI**: Use AI-based suggestions to fix identified vulnerabilities. [Use AI to fix security issues](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-remediate-issues/ai-based-remediations.md).
- **Create Jira Tickets**: Create Jira tickets for detected security issues directly from the UI. [Create Jira Tickets](../../../../../../security-testing-orchestration/~/changes/5/use-sto/jira-integrations.md).
- **Exempt issues**: Manage and exempt specific issues based on requirements. [Exemption workflows](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-exempt-issues/exemption-workflows.md)
- **Enforce Policies**: Apply OPA policies for control and governance. [Enforce OPA policies](../../../../../../security-testing-orchestration/~/changes/5/use-sto/enforce-sto-policies-for-governance/enforce-opa-policies.md).

| [Previous Secret Detection](../../../../../../security-testing-orchestration/~/changes/5/use-sto/set-up-sto-scans/secret-detection.md) | [Next Container Scanning](../../../../../../security-testing-orchestration/~/changes/5/use-sto/set-up-sto-scans/container-scanning.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Software Composition Analysis \(SCA\) is a security testing practice that identifies vulnerabilities in open-source dependencies and third-party libraries used in your applications. It ensures that your software is free from known risks, enabling you to manage the security and compliance of external components effectively.

With Harness Security Testing Orchestration \(STO\), you can seamlessly perform SCA using a wide range of . STO also applies its own features, such as results normalization, deduplication of findings from various scanners, and formatting results to make them actionable.