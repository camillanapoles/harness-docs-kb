---
title: "dast"
path: /security-testing-orchestration/~/changes/5/use-sto/sto-scanner-configuration/shared/custom-scan/dast.md
depth: 8
in_degree: 1
out_degree: 1
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

These settings apply to Custom Scan steps when both of these conditions are true:
1. The `policy_type` is `orchestratedScan` or `dataLoad`.
2. The `scan_type` is `instance`.
**Key**

```
instance_domain
```
**Value**

Domain of the application instance to scan. You can include the full path to the app in this field, or split the full path between the `instance_domain` and the `instance_path` settings. Example: `https://myapp.io/portal/us`

```
instance_path
```
Path to append to the application instance domain, if you're splitting the full path between the `instance_domain` and the `instance_path` settings. For example, you might specify the domain as `https://myapp.io` and the path as `/portal/us`.

One of the following: `HTTPS` is the default.

The TCP port used by the scanned app.

The username for authenticating with the scanned app.

You should create a Harness text secret with your encrypted password and reference the secret using the format `<+secrets.getValue("container-access-id")>`. For more information, go to [Add and reference text secrets](../../../../../../../../harness-platform/use-harness-platform/secrets/add-use-text-secrets.md).

Last updated 1 month ago

Was this helpful?

```
instance_protocol
```
```
HTTPS
```
```
HTTP
```
```
instance_port
```
```
instance_username
```
```
instance_password
```