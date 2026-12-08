---
title: "sto-supported-scanners"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/shared/sto-supported-scanners.md
depth: 7
in_degree: 1
out_degree: 55
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The following sections describe the scanners supported by Harness STO, based on the target type:
In addition to the listed supported scanners, the [Custom Scan step](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md) allows the use of various other scanners. For a complete list of supported scanners, refer to .

**Code repo scanners**

A code scanner can detect one or more of the following issue types in your source code. For information about the specific vulnerabilities detected by each scanner, go to the scanner provider's documentation.
- **SAST \(Static Application Security Testing\):** Known vulnerabilities in open-source and proprietary code.
- **SCA \(Software Composition Analysis\):** Known vulnerabilities in open-source libraries and packages used by the code.
- **Secrets:** Hard-coded secrets such as access keys and passwords.
- **IaC:** Known vulnerabilities in Infrastructure-as-Code files such as Terraform configurations.
- **Misconfigurations:** Known vulnerabilities in software configurations.

Open Source

Commercial
<details>
<summary>Menu</summary>

- [Aqua Trivy](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/trivy/aqua-trivy-scanner-reference.md) Orchestration, Ingestion
- [Bandit](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/bandit-scanner-reference.md) Orchestration, Ingestion
- [Brakeman](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/brakeman-scanner-reference.md) Orchestration, Ingestion
- [Coverity](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/coverity-scanner-reference.md) Ingestion
- [Gitleaks](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/gitleaks-scanner-reference.md) Orchestration, Ingestion
- [Grype](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/grype/grype-scanner-reference.md) Orchestration, Ingestion
- [ModelScan](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/modelscan.md) Orchestration, Ingestion
- [Open Source Vulnerabilities \(OSV\)](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/osv-scanner-reference.md) Orchestration, Ingestion
- [OWASP Dependency Check](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/owasp-scanner-reference.md) Orchestration, Ingestion
- [Reapsaw](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/reapsaw-scanner-reference.md) Ingestion
- [Semgrep Code \(*open-source option*\)](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/semgrep/semgrep-scanner-reference.md)Orchestration, Ingestion
- [SonarQube/SonarCloud \(*free option*\)](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/sonarqube-sonar-scanner-reference.md)Orchestration, Extraction, Ingestion
- [Checkov](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/checkov-iac-scan.md) Orchestration, Ingestion
- [Harness Code](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/harness-security-scanners/sast.md) Orchestration
- [Black Duck Hub](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/black-duck-hub-scanner-reference.md) Orchestration, Extraction, Ingestion
- [Checkmarx](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/checkmarx/checkmarx-scanner-reference.md) Orchestration, Extraction, Ingestion
- [Checkmarx One](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/checkmarx/checkmarxone-scanner-reference.md) Orchestration, Extraction, Ingestion
- [CodeQL](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/codeql-scanner-reference.md) Ingestion
- [Data Theorem](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/data-theorem-scanner-reference.md) Extraction, Ingestion
- [Fortify on Demand](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/fortify-on-demand-scanner-reference.md) Orchestration, Extraction, Ingestion
- [Fortify Static Code Analyzer](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/fortify-scanner-reference.md) Ingestion
- [Fossa](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/fossa-scanner-reference.md) Ingestion
- [GitHub Advanced Security](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/github-advanced-security.md) Orchestration, Extraction, Ingestion
- [Mend \(formerly WhiteSource\)](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/mend-scanner-reference.md) Orchestration, Extraction, Ingestion
- [Nexus IQ](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/nexus-scanner-reference.md) Orchestration, Extraction, Ingestion
- [Semgrep Code \(*paid option*\)](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/semgrep/semgrep-scanner-reference.md)Orchestration, Ingestion
- [Snyk Code](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/snyk/snyk-code-scanning.md) Orchestration, Ingestion
- [Snyk Infrastructure as Code](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/snyk/snyk-iac-scanning.md) Orchestration, Ingestion
- [Snyk Open Source](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/snyk/snyk-open-source.md) Orchestration, Ingestion
- [SonarQube/SonarCloud](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/sonarqube-sonar-scanner-reference.md) Orchestration, Extraction, Ingestion
- [Veracode](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/veracode-scanner-reference.md) Orchestration, Extraction, Ingestion
- [Wiz](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/wiz/repo-scans-with-wiz.md) Orchestration, Ingestion

</details>


**Artifact scanners**

An artifact scanner can detect one or more of the following issue types in your container images and other artifacts. For information about the specific vulnerabilities detected by each scanner, go to the scanner provider's documentation.
<details>
<summary>Links</summary>

- **SCA \(Software Composition Analysis\):** Known vulnerabilities in open-source libraries and packages used by the code.
- **Container Scanning:** Identify vulnerabilities in container images.
- [Grype](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/grype/grype-scanner-reference.md) Orchestration, Ingestion
- [Aqua Trivy](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/trivy/aqua-trivy-scanner-reference.md) Orchestration, Ingestion
- [Clair](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/clair-scanner-reference.md) Orchestration, Ingestion
- [Harness Container](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/harness-security-scanners/sca.md) Orchestration
- [Anchore Enterprise](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/anchore-enterprise-scanner-reference.md) Orchestration, Extraction, Ingestion
- [Aqua Security](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/aquasec-scanner-reference.md) Orchestration, Ingestion
- [AWS ECR](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/aws-ecr-scanner-reference.md) Extraction
- [Black Duck Hub](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/black-duck-hub-scanner-reference.md) Orchestration, Extraction, Ingestion
- [Docker Content Trust \(DCT\)](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/docker-content-trust-dct-scanner-reference.md) Orchestration, Ingestion
- [Mend \(formerly WhiteSource\)](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/mend-scanner-reference.md) Orchestration, Extraction, Ingestion
- [Prisma Cloud \(formerly Twistlock\)](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/prisma-cloud-scanner-reference.md) Orchestration, Extraction, Ingestion
- [Snyk Container](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/snyk/snyk-container-scanning.md) Orchestration, Ingestion
- [Sysdig](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/sysdig-scanner-reference.md) Orchestration, Ingestion
- [Tenable.io](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/tenable-scanner-reference.md) Orchestration, Ingestion
- [Wiz](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/wiz/artifact-scans-with-wiz.md) Orchestration, Ingestion
- [JFrog Xray](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/xray-scanner-reference.md) Ingestion

</details>


**Instance scanners**

An instance scanner scans a running application for vulnerabilities by simulating a malicious external actor exploiting known vulnerabilities. This is also known as a DAST \(Dynamic Application Security Testing\) scan.

For information about the specific vulnerabilities detected by each scanner, go to the scanner provider's documentation.
<details>
<summary>Links</summary>

- [Metasploit Framework](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/metasploit-scanner-reference.md) Orchestration, Ingestion
- [Nikto](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/nikto-scanner-reference.md) Orchestration, Ingestion
- [Nmap \("Network Mapper"\)](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/nmap-scanner-reference.md) Orchestration, Ingestion
- [OpenVAS](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/openvas-scanner-reference.md) Orchestration, Ingestion
- [ZAP](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/zap/zap-scanner-reference.md) Orchestration, Ingestion
- [Burp Enterprise](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/burp-scanner-reference.md) Orchestration, Extraction, Ingestion
- [Traceable](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/traceable-step-configuration.md) Orchestration, Extraction, Ingestion
- [Fortify on Demand](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/fortify-on-demand-scanner-reference.md) Extraction, Ingestion
- [HCL AppScan](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/hql-appscan-scanner-reference.md) Ingestion
- [Qualys Web Application Scanning \(WAS\)](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/qualys-web-app-scanner-reference.md) Ingestion
- [Tenable.io Nessus vulnerability scan](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/tenable-scanner-reference.md) Orchestration, Ingestion
- [Tenable.io Nessus web app scan](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/tenable-scanner-reference.md) Orchestration, Ingestion

</details>


**Configuration scanners**

The following scanners detect misconfigurations in your cloud environment that can result in vulnerabilities. For information about the specific vulnerabilities detected by each scanner, go to the scanner provider's documentation.
- [ScoutSuite](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/scoutsuite-scanner-reference.md) Ingestion
- [Prowler](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/prowler-scanner-reference.md) Orchestration, Ingestion
- [AWS Security Hub](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/aws-security-hub-scanner-reference.md) Extraction, Ingestion

**Other scanners**

If you use a scanner that isn't listed above, you can still ingest your scan results into STO.
- If your scanner can publish to SARIF format, go to [Ingest SARIF scan results into STO](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/ingest-sarif-data.md).
- For other scanners, go to [Ingest results from unsupported scanners](../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/ingesting-issues-from-other-scanners.md).

Last updated 1 month ago

Was this helpful?