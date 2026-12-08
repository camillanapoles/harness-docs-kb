---
title: "token"
path: /security-testing-orchestration/~/changes/5/use-sto/harness-security-scanners/shared/step-palette/tool/product/token.md
depth: 10
in_degree: 1
out_degree: 1
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The access token used to log in to a specific product in the scanner. This is required for some scans. In most cases this is a password or an API key. You should create a Harness text secret with your encrypted token and reference the secret using the format `<+secrets.getValue("container-access-id")>`. For more information, go to [Add and Reference Text Secrets](../../../../../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md).

Last updated 1 month ago

Was this helpful?