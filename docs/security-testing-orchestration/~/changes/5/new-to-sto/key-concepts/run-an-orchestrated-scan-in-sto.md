---
title: "run-an-orchestrated-scan-in-sto"
path: /security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/run-an-orchestrated-scan-in-sto.md
depth: 6
in_degree: 56
out_degree: 5
images_b64: 0
---
### Example workflowsDirect link to heading(example-workflows)

Here are some example workflows that illustrate how to set up an orchestration scan:
- [Container image scans with Aqua Trivy](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/trivy/container-scan-aqua-trivy.md)
- [DAST app scans using Zed Attack Proxy \(ZAP\)](../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/zap/dast-scan-zap.md)

### See alsoDirect link to heading(see-also)
- [Harness STO scanner support](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/scanners.md)
- [Run an ingestion-only scan in an STO pipeline](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md)

| [Previous STO scan modes](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/sto-workflows-overview.md) | [Next Ingestion mode](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

In an *orchestration scan*, you scan a target and ingest the results in one step. Orchestration scans are the easiest to set up and are a great way to get started with STO.

To set up an orchestration scan, you specify information such as:
- The scan tool and settings.
- Access credentials to access the object to scan \(if the object is remote\).
- Information about the object to scan. This information depends on the object type:
 - Container image — image type, domain, owner, project, and tag
 - Code repo — project and branch
 - Instance \(website\) — identifier, environment, domain, path, protocol, port

STO supports orchestration scans for popular open-source scanners such as Aqua-Trivy and Bandit as well as commercial scanners such as SonarQube. For a complete list of supported scanners, go to [Harness STO scanner support](../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/sto-whats-supported/scanners.md).