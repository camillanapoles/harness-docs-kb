---
title: "cli-reference"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/cli-reference.md
depth: 4
in_degree: 9
out_degree: 2
images_b64: 0
---
### Installation parameters for YAMLDirect link to heading(installation-parameters-for-yaml)

Base values are provided through `override.yaml` and optional override files.

Parameter

Default

Description

`cluster.version`
Workflow / installer package version

`cluster.name`

`harness`

`cluster.tfi.dns`
External DNS name for the platform

`cluster.tfi.userEmail`
Admin user email

`cluster.tfi.userPassword`
Admin user password

`cluster.tfi.storageClass`
Storage class for persistent volumes

`cluster.tfi.ingressType`

`nginx`

Ingress type \(`nginx` or `istio`\)

`cluster.airGapEnabled`

`false`

Enable air-gapped mode

`cluster.imageRegistryHost`
Private registry host \(air-gap\)

`cluster.imageRegistryPathPrefix`
Private registry path prefix \(air-gap\)

`cluster.imageRegistryUsername`
Private registry username \(air-gap\)

`cluster.imageRegistryPassword`
Private registry password/token \(air-gap\)

### Installation parameters for command lineDirect link to heading(installation-parameters-for-command-line)

The following table lists the parameters you pass on the `helm` command line:

`-n, --namespace`

Kubernetes namespace for installation

`--create-namespace`

Create namespace if it does not exist

`-f override.yaml`

Base values file

`-f override-<ingress>.yaml`

Ingress-specific override file

`--set-file cluster.helmValues.harness=...`

Inject `harness-values.yaml` during discovery flow

Flag

`--dns`

`$(hostname -f)`

`--version`
Platform installer version

`--email`

`admin@<domain>`

`--password`

Auto-generated

`--release-name`

`platform-installer`

Helm release name

`--dry-run`

Preview without executing

`--registry-host`
Registry hostname \(e.g., `registry.example.com` or `registry.example.com/namespace`\)

`--registry-prefix`
Path prefix within registry

`--registry-user`
Registry username

`--registry-password`
Registry password or token

`--pi-set`
Additional Helm `--set` values \(full path, e.g., `cluster.tfi.storageClass=gp2`\)

`--pi-values`
Additional Helm values files \(`-f` equivalent\)

`--pi-set-file`
Additional Helm `--set-file` values

`-i, --pi-args`
Input args to the installer, auto-prefixed with `cluster.tfi.`

| [Previous Audit Log](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/audit-log.md) | [Next Troubleshooting](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/troubleshooting.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic lists the installation parameters for both the **helm** and **clustermgr** flows. Select the tab that matches the method you use. The two flows accept different names for the same setting.