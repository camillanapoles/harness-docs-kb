---
title: "supported-infrastructures"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/shared/supported-infrastructures.md
depth: 7
in_degree: 1
out_degree: 1
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

STO uses [CI build infrastructures](../../../../../../../continuous-integration/use-harness-ci/use-harness-ci/set-up-build-infrastructure/which-build-infrastructure-is-right-for-me.md) to orchestrate scans and ingest issues. The following table shows STO support for each infrastructure type.

Operating System

Architecture

Harness Cloud

Self-managed local runner

Self-managed AWS/GCP/Azure VMs

Self-managed Kubernetes cluster

Linux

amd64

✅ Supported

Windows

✅ Ingestion mode only

❌ Not supported

Roadmap

MacOS

\***ARM64**

Aqua Security, GitHub Advanced Security, and Mend \(formerly WhiteSource\) scanners do not support Linux arm64.

Last updated 1 month ago

Was this helpful?