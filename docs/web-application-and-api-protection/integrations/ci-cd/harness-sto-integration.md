---
title: "harness-sto-integration"
path: /web-application-and-api-protection/integrations/ci-cd/harness-sto-integration.md
depth: 3
in_degree: 3
out_degree: 7
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Make a note of the following before you proceed with the integration:
- Make sure that you have the Scan ID. To obtain this scan ID, navigate to **Testing** → **Scans**, select the scan, and from the browser URL, copy the ID. For example, if the browser URL is `https://app.traceable.ai/api-testing-scans-v2/scan-v2/123a4b42-14e9-4320-ab1d-ef5fb8c3e23e/issues?time=1d...`, then the scan ID is `123a4b42-14e9-4320-ab1d-ef5fb8c3e23e`.
- Make sure that you have the Runner ID. To obtain the runner ID, navigate to **Testing** → **Runners**, and copy the ID from the **Runner ID** column corresponding to the relevant runner.
- Make sure that you have the Traceable API Token. For the steps to obtain this, go to [Public APIs](../../../web-application-and-api-protection/settings/public-apis.md).
* * *

## Set up the integrationDirect link to heading(set-up-the-integration)

To set up the Harness STO integration, you must log in to your Harness account and navigate to the **Security Testing Orchestration** module.

For information on how to set up the integration, go to [Traceable step configuration](../../../security-testing-orchestration/use-sto/sto-scanner-configuration/traceable-step-configuration.md).
* * *

## Next stepsDirect link to heading(next-steps)

Go to [Azure DevOps](../../../web-application-and-api-protection/integrations/ci-cd/azure-devops.md) for details.

Go to [GitHub actions](../../../web-application-and-api-protection/integrations/ci-cd/github-actions.md) for details.

Go to [GitLab integration](../../../web-application-and-api-protection/integrations/ci-cd/gitlab-integration-1.md) for details.

| [Previous Configure AST Scans in GitLab CI/CD](../../../web-application-and-api-protection/integrations/ci-cd/gitlab-integration-1.md) | [Next Harness Code Integration](../../../web-application-and-api-protection/integrations/ci-cd/harness-code-integration.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

[Security Testing Orchestration \(STO\)](../../../security-testing-orchestration.md) is a module in the Harness suite of products that automates the execution and management of security scans as part of CI/CD pipelines. It enables your teams to test various components of your pipelines, remediate the detected vulnerabilities, and enforce governance policies to ensure that the vulnerabilities do not reach your customers. With STO, you can run various security scanners, such as SAST and DAST, directly in your CI/CD pipelines. It gives you a unified results view, removes duplicate vulnerabilities, and highlights new and critical ones.

Traceable integrates with Harness STO, supporting multiple modes for displaying your security vulnerabilities in STO. This is facilitated using either of the following methods:
- Initiating a scan run within a scan.
- Fetching results of an existing scan from a downloaded scan file.
- Importing the latest scan run data from a scan in Traceable.

Go to [Traceable Step Configuration](../../../security-testing-orchestration/use-sto/sto-scanner-configuration/traceable-step-configuration.md) to learn about these methods.

This integration enables you to include API security testing results into your CI/CD pipelines and view them alongside other detected vulnerabilities in your Harness dashboard.