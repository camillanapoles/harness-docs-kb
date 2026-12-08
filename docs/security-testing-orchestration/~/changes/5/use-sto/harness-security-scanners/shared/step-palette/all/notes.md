---
title: "notes"
path: /security-testing-orchestration/~/changes/5/use-sto/harness-security-scanners/shared/step-palette/all/notes.md
depth: 9
in_degree: 1
out_degree: 1
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

- UI configuration support is currently limited to a subset of scanners. You can set up other scanners using a [Custom Ingest](../../../../../../../../../security-testing-orchestration/~/changes/5/use-sto/sto-custom-scanning-and-ingestion/custom-scan-reference.md) step.
- Each step shows only the options that apply to a specific workflow. If you're setting up a repository scan, for example, the UI won't show Container Image settings.
- Docker-in-Docker is not required for these steps *unless* you're scanning a container image on a Kubernetes or Docker build infrastructure. If you're scanning a repository using Semgrep, for example, you don't need to add a DinD background step.
- Support is currently limited to Kubernetes and Harness Cloud AMD64 build infrastructures only.

Last updated 1 month ago

Was this helpful?