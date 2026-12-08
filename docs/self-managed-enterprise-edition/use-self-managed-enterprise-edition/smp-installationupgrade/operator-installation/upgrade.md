---
title: "upgrade"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/upgrade.md
depth: 4
in_degree: 6
out_degree: 4
images_b64: 0
---
## UpgradeDirect link to heading(upgrade)

You can upgrade the Harness SMP Operator and the Harness Platform separately, and perform both upgrades through the Installer UI. An operator upgrade updates the `platform-installer` Helm release, and a platform upgrade updates Harness SMP itself.

There are two upgrade types, and each one targets a different component.
- **Operator upgrade**: Upgrades the `platform-installer` Helm release.
- **Platform upgrade**: Upgrades the Harness SMP.
* * *

## What will you learn in this topic?Direct link to heading(what-will-you-learn-in-this-topic)

By the end of this topic, you will be able to:
- to a newer Harness Operator version.
- by uploading and applying a workflow bundle.
* * *

## Before you beginDirect link to heading(before-you-begin)

Before you upgrade, ensure you have the following:
- **A running installation**: A deployed SMP Operator that passes the verification checks. Go to [Post-installation checks](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/post-installation-checks.md) for details.
- **Installer UI access**: The admin email and password you supplied during installation, and the DNS hostname you installed with.
- **Target versions**: The operator version or workflow version you upgrade to. Go to [Releases](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/releases.md) to look up available versions.
- **Private registry contents \(air-gapped only\)**: The target operator version mirrored into your private registry.
* * *

## Upgrade the operatorDirect link to heading(upgrade-the-operator)

An operator upgrade updates the `platform-installer`. Trigger it from the Installer UI by supplying the version you want.
1. Open the Installer UI at `https://<YOUR_DNS>/pi`
2. Navigate to **Upgrade Cluster** → **Upgrade Operator**
3. Enter the Harness Operator version you want to upgrade to
4. Click **Trigger Upgrade**

**AIR-GAPPED ENVIRONMENTS**

For air-gapped customers, the operator version you want to upgrade to must already be available in your private registry before initiating the upgrade.
* * *

## Upgrade the platformDirect link to heading(upgrade-the-platform)

A workflow upgrade is performed when upgrading Harness SMP. Download the workflow bundle for the target version, upload it through the Installer UI, and then apply it.

### Step 1: Download the workflow bundleDirect link to heading(step-1-download-the-workflow-bundle)

Retrieve the workflow bundle for the version you upgrade to.

### Step 2: Upload via the installer UIDirect link to heading(step-2-upload-via-the-installer-ui)

Make the downloaded bundle available to the operator.
1. Open the Installer UI at `https://<YOUR_DNS>/pi`
2. Navigate to **Upgrade Cluster**
3. Click **Upload Workflow Version** and upload the `workflow-<VERSION>.tgz` file

### Step 3: Apply the upgradeDirect link to heading(step-3-apply-the-upgrade)

Select the version you uploaded and confirm the changes to start the upgrade.
1. Select the uploaded version from the dropdown
2. Click **Next**
3. Review the changes
4. Click **Apply**

**PRIVATE REGISTRY**

For air-gapped environments, ensure all images for the target version are available in your private registry before initiating the upgrade.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

If an operator or platform upgrade fails or does not complete as expected, go to [Troubleshooting and support](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/troubleshooting.md) to diagnose and resolve the issue.
* * *

## Related articlesDirect link to heading(related-articles)

Go to these topics for more detail on upgrade prerequisites and verification.
- [Releases](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/releases.md): Look up the latest operator and workflow versions.
- [Post-installation checks](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/post-installation-checks.md): Verify the deployment after an upgrade completes.
- [Troubleshooting and support](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/troubleshooting.md): Resolve common issues.

| [Previous Post-Installation Checks](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/post-installation-checks.md) | [Next Workflow Tasks](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/workflow-tasks.md) |

Last updated 1 month ago

Was this helpful?
```bash
curl -L -o workflow-<VERSION>.tgz \

 "https://github.com/harness/helm-charts/releases/download/harness-<VERSION>/workflow-<VERSION>.tgz"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.