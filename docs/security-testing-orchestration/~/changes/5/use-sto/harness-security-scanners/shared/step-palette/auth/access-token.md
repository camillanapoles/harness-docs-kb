---
title: "access-token"
path: /security-testing-orchestration/~/changes/5/use-sto/harness-security-scanners/shared/step-palette/auth/access-token.md
depth: 9
in_degree: 1
out_degree: 1
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The access token to log in to the scanner. This is usually a password or an API key.

You should create a Harness text secret with your encrypted token and reference the secret using the format `<+secrets.getValue("my-access-token")>`. For more information, go to [Add and Reference Text Secrets](../../../../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md).

Last updated 1 month ago

Was this helpful?