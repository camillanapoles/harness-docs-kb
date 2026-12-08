---
title: "sto-deployments"
path: /security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/sto-deployments.md
depth: 6
in_degree: 35
out_degree: 6
images_b64: 0
---
### Harness SaaSDirect link to heading(harness-saas)
- Harness SaaS fully supports all scanner integrations listed in the [Supported Scanners](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/scanners.md) documentation.
- STO leverages continuous integration \(CI\) build infrastructures to manage scans and process identified issues. The [Infrastructure](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/infrastructure.md) document lists the infrastructure types STO supports.
- Harness SaaS includes all the features outlined in the [Harness STO Features](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/features.md) documentation.

### Harness Self-Managed Enterprise Edition \(SMP\)Direct link to heading(harness-self-managed-enterprise-edition-smp)

All [STO features](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/features.md) supported in are also supported in Self-Managed Enterprise Edition with the following exceptions:
- Harness AI
- [Custom Dashboards](../../../../../../harness-platform/use-harness-platform/harness-dashboards/dashboard-legacy/create-dashboards.md) is a licensed functionality on Self-Managed Enterprise Edition. Contact [Harness Support](mailto:support@harness.io) to obtain the license.
- You cannot run SaaS-based scans if there is no connectivity between Harness and the external SaaS environment.

### Harness SMP in offline environmentsDirect link to heading(harness-smp-in-offline-environments)

If you're running Harness Self-Managed Enterprise Edition in an offline environment, note the following:
- SaaS-based scanners require network connectivity between Harness and the scanner’s external SaaS environment to function. In an offline environment, SaaS-based scans cannot be executed.
- All STO scanners are supported in both Harness SaaS and Self-Managed Enterprise Edition. Harness regularly updates the container images it uses to run STO scans. If you're running STO in an offline environment, Harness recommends that you download your STO images regularly to ensure that your scanners are up-to-date. For more information, go to [Configure your pipeline to use STO images from private registry](../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/configure-pipeline-to-use-sto-images-from-private-registry.md).

| [Previous Infrastructure](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/infrastructure.md) | [Next Scan Code End-to-End with STO](../../../../../../security-testing-orchestration/~/changes/5/use-sto/scan-code-end-to-end-with-sto.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This document outlines the supported capabilities in Harness STO, including integrations, features, and infrastructure. The supported details are categorized based on deployment type:
1.
2.
3.