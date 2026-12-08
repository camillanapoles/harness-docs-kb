---
title: "root-access-requirements"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/shared/root-access-requirements.md
depth: 7
in_degree: 1
out_degree: 1
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

You need to run the scan step with root access if either of the following apply:
- You need to add trusted certificates to your scan images at runtime.

You can utilize custom STO scan images and pipelines to run scans as a non-root user. For more details, refer [Configure your pipeline to use STO images from private registry](../../../../../../../security-testing-orchestration/~/changes/5/troubleshooting-and-resources/sto-use-cases/set-up-sto-pipelines/configure-pipeline-to-use-sto-images-from-private-registry.md).

Last updated 1 month ago

Was this helpful?