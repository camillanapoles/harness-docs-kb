---
title: "ar-security"
path: /artifact-registry/use-artifact-registry/platform-integrations/security-integrations/ar-security.md
depth: 4
in_degree: 4
out_degree: 2
images_b64: 0
---
## Next stepsDirect link to heading(next-steps)
- [Supply Chain Security](../../../../software-supply-chain-assurance/index.md) for comprehensive SBOM and vulnerability scanning
- [Security Testing Orchestration](../../../../security-testing-orchestration/index.md) to orchestrate security tests in pipelines
- [Artifact Registry and Secure Software Delivery](../../../../artifact-registry/use-artifact-registry/platform-integrations/security-integrations/ssd-ar-integrations.md) for end-to-end security workflows

| [Previous Secure Software Delivery](../../../../artifact-registry/use-artifact-registry/platform-integrations/security-integrations/ssd-ar-integrations.md) | [Next Signing Keys](../../../../artifact-registry/use-artifact-registry/signing-keys.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This guide explains how to configure and review security scanners in your Harness Artifact Registry.

**DEFAULT PROJECT-LEVEL SCANNER**

The security scanner pipeline operates within a default project context, regardless of the registry's scope level \(Account, Organization, or Project\). This section explains the project requirements for each registry scope.

#### Project-level registryDirect link to heading(project-level-registry)

When a registry is created at the project level, the scanner pipeline automatically runs in the same project. No additional configuration is required.

#### Organization-level registryDirect link to heading(organization-level-registry)

For registries created at the organization level:
1. Create a project named `default_project` within the organization that contains the registry
2. The scanner pipeline will automatically use this project for scanning operations

**Example:**
- Registry in organization "default" → Create `default_project` in "default" organization
- Registry in organization "custom\_org" → Create `default_project` in "custom\_org" organization

#### Account-level registryDirect link to heading(account-level-registry)

For registries created at the account level:
1. Locate the "default" organization \(automatically created with your account\)
2. Create a project named `default_project` within the "default" organization
3. The scanner pipeline will use this project for all account-level registry scans

### Configure security scannersDirect link to heading(configuring-security-scanners)

To set up automated security scanning for your container images, perform the following steps. This configuration enables vulnerability detection and generates detailed reports each time you push a new image to your registry.

Harness Artifact Registry Security Configuration

#### Select a registryDirect link to heading(select-a-registry)

To begin configuration, perform the following steps:
1. Navigate to your Artifact Registry module
2. Select the registry you want to configure security scanning for

#### Access configurationDirect link to heading(access-configuration)

Locate the security settings for your registry:
1. Go to the **Configuration** tab
2. Locate the **Security** section

#### Review integrated security scannersDirect link to heading(review-integrated-security-scanners)

Harness Artifact Registry integrates with the Harness Security modules \([Supply Chain Security](../../../../software-supply-chain-assurance/index.md) and [Security Testing Orchestration](../../../../security-testing-orchestration/index.md)\) for scanning. Depending on your registry type and licenses, the following scanners are available:
- **SBOM:** Generates a Software Bill of Materials
- **AquaTrivy:** Comprehensive vulnerability scanning
* * *

#### Security pipeline creationDirect link to heading(security-pipeline-creation)

When you configure security scanning, Harness automatically creates a security scanner pipeline called **HARNESS ARTIFACT SCAN PIPELINE**. This pipeline includes:
- A supply chain security \(SCS\) stage
- Inline steps for either:
 - SBOM scanning
 - AquaTrivy security scanning

The specific scan performed depends on your selection in the Artifact Registry configuration.

Harness Artifact Registry Security Scan Pipeline

### ConclusionDirect link to heading(conclusion)

With security scanning configured, your Artifact Registry integrates with Harness Security modules to check for vulnerabilities in your container images. You can view scan results directly in the Harness platform and take action on any security findings. This integration helps ensure your container images meet your organization's security requirements before deployment.