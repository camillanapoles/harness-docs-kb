---
title: "workflow"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/shared/custom-scan/workflow.md
depth: 8
in_degree: 1
out_degree: 4
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This workflow applies to scanner integrations that support [`orchestratedScan`](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/run-an-orchestrated-scan-in-sto.md) or [`dataLoad`](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/extraction-scans.md) scan modes.
1. Add a **Build** or **Security** stage to your pipeline.
2. If you're scanning a code repository, set up your [codebase](../../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md).
3. Add a [Custom Scan](../../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md) step.
4. Review the for additional requirements and relevant information.
If you're setting up a scan on a Kubernetes or Docker build infrastructure, you need to add a to the stage.
5. Add the relevant `key:value` pairs to **Settings**.

Last updated 1 month ago

Was this helpful?