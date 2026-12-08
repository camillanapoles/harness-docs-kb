---
title: "config"
path: /security-testing-orchestration/~/changes/5/use-sto/harness-security-scanners/shared/custom-scan/config.md
depth: 8
in_degree: 1
out_degree: 1
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The following settings apply to scanners where the `scan_type` is `configuration`.

**Key**

```
configuration_type
```
**Value**

```
aws_account
```
**Configuration access**

You can use these settings to access your configuration.

You should create [Harness text secrets](../../../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md) with your encrypted access token and access it using the format `<+secrets.getValue("my-secret")>`.

```
configuration_region
```
```
configuration_environment
```
```
configuration_access_id
```
```
configuration_access_token
```
Last updated 1 month ago

Was this helpful?