---
title: "workflow-repo"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/shared/custom-scan/workflow-repo.md
depth: 8
in_degree: 1
out_degree: 5
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

1. Add a Build or Security stage to your pipeline.
2. If you're setting up an [`orchestratedScan`](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/run-an-orchestrated-scan-in-sto.md) or a [`dataLoad`](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/extraction-scans.md) scan of a code repository, set up your [codebase](../../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/codebase-configuration/create-and-configure-a-codebase.md).
3. If you're setting up an [`ingestionOnly`](../../../../../../../../security-testing-orchestration/~/changes/5/new-to-sto/key-concepts/ingest-scan-results-into-an-sto-pipeline.md) scan, add a Run step and set it up to save your scan results to a shared folder.
The step might run the scan locally, download results from an external source, or copy results from another location in the workspace into the shared folder.
4. Add a [Custom Scan](../../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md) step.
5. Review the for additional requirements and relevant information.
If you're running an orchestrated or extraction scan on a Kubernetes or Docker build infrastructure, you need to add a to the stage.
6. Add the following `key:value` pairs to **Settings**.

Last updated 1 month ago

Was this helpful?