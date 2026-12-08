---
title: "helm-chart-provenance"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/helm-installation/helm-chart-provenance.md
depth: 4
in_degree: 3
out_degree: 3
images_b64: 0
---
## Before you beginDirect link to heading(before-you-begin)

Make sure you have shell access to a machine where you can install GnuPG and run Helm commands before you start verifying charts.

## How to verify signed Helm chartsDirect link to heading(how-to-verify-signed-helm-charts)

### Step 1: Install GnuPGDirect link to heading(step-1-install-gnupg)

First, ensure you have GnuPG installed to handle the GPG keys.

```bash
apk add --no-cache gnupg
```
### Step 2: Import the GPG public keyDirect link to heading(step-2-import-the-gpg-public-key)

Import the Harness public key used to sign the charts. This key will be used to verify the signature.

```bash
gpg --keyserver hkps://keys.openpgp.org --receive-keys '6117ED4CA5F4605DBF4353F41F6E943934E6D138'
```
### Step 3: Convert keyring to legacy formatDirect link to heading(step-3-convert-keyring-to-legacy-format)

Convert the GPG keyring to a legacy format to be recognized by Helm provenance verification.

```bash
gpg --export >~/.gnupg/pubring.gpg
gpg --export-secret-keys >~/.gnupg/secring.gpg
```
### Step 4: Verify the Helm chartDirect link to heading(step-4-verify-the-helm-chart)

Helm charts can be verified by downloading the chart or pulling it from the Helm repository.

#### a. verify downloaded chartDirect link to heading(a-verify-downloaded-chart)

Download the Helm chart and its corresponding provenance file from the [**GitHub releases page**](https://github.com/harness/helm-charts/releases/tag/harness-0.24.0) \(`*.tgz` and `*.tgz.prov` under Assets\).

#### b. verify using Helm repositoryDirect link to heading(b-verify-using-helm-repository)

Add the Harness repository, then pull and verify the chart directly from it:
1. Add the Harness Helm repository:
2. Update the Helm repository:
3. Pull the chart and verify it with the specified chart version:

### Step 5: Successful verificationDirect link to heading(step-5-successful-verification)

A successful verification will display output similar to the following:
* * *

**ADDITIONAL INFORMATION**

Go to the [official Helm documentation](https://helm.sh/docs/topics/provenance/) for more details on Helm chart signing and verification.

| [Previous Manage Feature Flags](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/helm-installation/manage-feature-flags.md) | [Next Operator Installation](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation.md) |

Last updated 5 days ago

Was this helpful?
```
helm verify harness-0.24.0.tgz
```
```
helm repo add harness https://harness.github.io/helm-charts/
```
```
helm repo update
```
```bash
helm pull --verify harness/harness --version=0.24.0
```
```perl
Signed by: Harness Inc. (Main key for Helm chart signing) <secops@harness.io>
Using Key With Fingerprint: 6117ED4CA5F4605DBF4353F41F6E943934E6D138
Chart Hash Verified: sha256:a1af3a0b8b54050070e15953c1c964a595720be2640c59fb2df947c259d18247
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Harness Helm charts are now signed to ensure they are secure and trustworthy.

Starting with version [0.24.0](../../../../release-notes/platform/self-managed-enterprise-edition.md), you can verify the integrity and origin of the charts using GPG keys with Helm's provenance feature.