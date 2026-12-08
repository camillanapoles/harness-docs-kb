---
title: "smp-operator-overview"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/smp-operator-overview.md
depth: 4
in_degree: 2
out_degree: 15
images_b64: 0
---
### What you will learn from this topicDirect link to heading(what-will-you-learn-in-this-topic)

By the end of this topic, you will be able to:
- during a Harness Platform installation.
- between Helm and the clustermgr CLI.
- from prerequisites through to the installer UI.
- to find prerequisites, installation, upgrade, and troubleshooting topics.
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you install the Harness Platform with the SMP Operator, ensure you have the following:
- **Kubernetes cluster**: A cluster that meets the required resource profiles and node sizing. Go to [Kubernetes cluster requirements](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/kubernetes-cluster-requirements.md) to review requirements.
- **Storage classes**: Storage classes configured for EKS, AKS, or GKE. Go to [Storage classes](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/storage-classes.md) to review configuration.
- **DNS and TLS certificates**: DNS resolution and certificate management for your installation. Go to [DNS and TLS certificates](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/dns-and-tls-certificates.md) to review configuration.
- **Registry access**: Online or air-gapped registry configuration for pulling platform images. Go to [Registry setup](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/registry-setup.md) to review configuration.
* * *

### Interactive walkthroughDirect link to heading(interactive-walkthrough)

Watch this video to learn how to use the Harness SMP Operator to bootstrap the Harness Platform in your Kubernetes cluster.

Bootstrap the Harness Platform with the Harness SMP Operator
* * *

### Operator capabilitiesDirect link to heading(operator-capabilities)

The operator manages the components required to run the Harness Platform in your cluster, so you do not configure each one separately.
- **Deploys**: the Harness Platform Installer Helm chart into your cluster
- **Configures**: registry credentials for pulling platform images
- **Manages**: ingress integration
- **Supports**: air-gapped installations with private registries
- **Handles**: upgrades of existing installations
* * *

### Deployment methodsDirect link to heading(deployment-methods)

Select the method that matches how much of the bootstrap you want to control directly.

The operator can be deployed in two ways:
- Install the `platform-installer` Helm chart directly with `helm install`
- Use the `clustermgr` CLI to bootstrap the chart for you.

The [Install with the SMP Operator](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/install-with-smp-operator.md) guide covers both methods.
* * *

### Quick startDirect link to heading(quick-start)

Complete these steps in order to reach a running installation and open the installer UI.
1. Review the [Prerequisites](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites.md)
2. Follow the [Install with the SMP Operator](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/install-with-smp-operator.md) guide using **helm** or **clustermgr**
3. Run [Post-installation checks](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/post-installation-checks.md)
4. Access the installer UI at `https://<your-dns>/pi`
* * *

### StructureDirect link to heading(structure)

The SMP Operator documentation is organized into the following sections.

#### PrerequisitesDirect link to heading(prerequisites)

Essential requirements before installing. Go to [Prerequisites](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites.md) for details.
- [Kubernetes cluster requirements](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/kubernetes-cluster-requirements.md): Resource profiles and node sizing.
- [Storage classes](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/storage-classes.md): EKS, AKS, GKE.
- [DNS and TLS certificates](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/dns-and-tls-certificates.md): DNS resolution and certificate management.
- [Registry setup](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/registry-setup.md): Online and air-gapped registry configuration.

#### InstallationDirect link to heading(installation)

Go to [Installation](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install.md) for installation methods and post-installation validation.
- [Install with the SMP Operator](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/install-with-smp-operator.md): Online and air-gapped installation.
- [CLI reference](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/cli-reference.md): All flags and options.
- [FIPS-compliant installation](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/fips-compliant-installation.md)
- [Post-installation checks](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/post-installation-checks.md)

#### UpgradeDirect link to heading(upgrade)

Go to [Upgrade](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/upgrade.md) for operator and platform upgrade steps.

#### Workflow tasksDirect link to heading(workflow-tasks)

Go to [Workflow tasks](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/workflow-tasks.md) for pre-defined automation tasks.

#### Advanced configurationDirect link to heading(advanced-configuration)

Go to [Advanced configuration](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/index.md) for deep-dive configuration topics.

#### Support and troubleshootingDirect link to heading(support-and-troubleshooting)

Go to [Support and troubleshooting](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/troubleshooting.md) to resolve common issues.
* * *

### Related articlesDirect link to heading(related-articles)

Go to these topics for more detail on each part of the operator workflow.
- [Prerequisites](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites.md): Review cluster, storage, DNS, TLS, and registry requirements before you install.
- [Install with the SMP Operator](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/install-with-smp-operator.md): Install the Harness Platform using Helm or the clustermgr CLI.
- [CLI reference](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/cli-reference.md): Review installation parameters across both the helm and clustermgr flows.
- [Support and troubleshooting](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/troubleshooting.md): Resolve common issues with your installation.

| [Previous Operator Installation](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation.md) | [Next Prerequisites](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Harness SMP Operator is a tool that bootstraps the Harness Platform in your Kubernetes cluster. It handles namespace creation, registry credentials, Helm chart deployment, and ingress integration, providing a streamlined installation experience for both online and air-gapped environments.