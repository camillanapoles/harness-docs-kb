---
title: "workflow-tasks"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/workflow-tasks.md
depth: 4
in_degree: 4
out_degree: 4
images_b64: 0
---
## TroubleshootingDirect link to heading(troubleshooting)

If a workflow task fails or does not complete, go to [Troubleshooting and support](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/troubleshooting.md) to diagnose and resolve the issue.
* * *

### Related articlesDirect link to heading(related-articles)

Go to these topics for more detail on verifying and upgrading your installation.
- [Post-installation checks](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/post-installation-checks.md): Verify the deployment after a task completes.
- [Upgrade](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/upgrade.md): Upgrade the operator and the platform through the Installer UI.
- [Troubleshooting and support](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/troubleshooting.md): Resolve common issues.

| [Previous Upgrade](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/upgrade.md) | [Next Advanced Configuration](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Workflow tasks are pre-defined automation units that the Installer UI executes. Each task is a YAML definition containing Helm releases, scripts, or namespace operations. You run a task from the Installer UI to install a component, generate certificates, or update a platform setting such as the license or feature flags.
* * *

### What will you learn in this topic?Direct link to heading(what-will-you-learn-in-this-topic)

By the end of this topic, you will be able to:
- Identify which task performs the operation you need from the .
- Upgrade the Helm release with .
- Install the Istio stack with .
- Rotate self-signed certificates with .
- Update your license or feature flags with and .
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you run a workflow task, ensure you have the following:
- **A running installation**: A deployed SMP Operator that passes the verification checks. Go to [Post-installation checks](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/post-installation-checks.md) for details.
- **Installer UI access**: The admin email and password you supplied during installation.
- **Task inputs**: The values the task you run requires, listed in that task's section.
* * *

### Available tasksDirect link to heading(available-tasks)

Each task in the following table has its own section that covers the inputs it accepts and the steps to run it.

Task

Description

Upgrades the Platform Installer Helm release

Installs Istio components \(base, istiod, ingressgateway, gateway, virtualservice\)

Generates self-signed TLS certificates and restarts services

Installs the Harness Delegate into the cluster

Updates the Harness SMP license on ng-manager

Updates Harness feature flags configmap
* * *

### PlatformInstallerDirect link to heading(platforminstaller)

This component manages the `platform-installer` Helm release. You can view and edit Helm values, and trigger a Helm upgrade from the Installer UI.

#### UsageDirect link to heading(usage)

Edit the Helm values and apply them with an upgrade by following the steps below:
1. Click on **platform-installer**.
2. Edit values under **user/values.yaml** as needed.
3. Click **Helm Upgrade** to apply the changes.
* * *

### IstioInstallDirect link to heading(istioinstall)

This component installs the full Istio stack in sequence. The task combines Helm items that deploy Istio itself with script items that create the routing resources.

#### Helm itemsDirect link to heading(helm-items)

The following Helm items deploy the Istio components.

Item

Chart

`istio-base`

Istio CRDs and base resources

`istiod`

`istio/istiod`

Istio control plane

`istio-ingressgateway`

`istio/gateway`

#### Script itemsDirect link to heading(script-items)

The following script items create the Istio resources for the installer.

Creates an Istio `Gateway` resource with HTTPS/TLS configuration

`istio-virtualservice`

Creates a `VirtualService` routing `/pi` and `/pimgr` to installer services

#### Configurable inputsDirect link to heading(configurable-inputs)

Set the following inputs when you target a Gateway other than the default.

Input

Default

`istioGatewayName`

`public`

Name of the Istio Gateway resource

`istioGatewayNamespace`

Installer namespace

Namespace for the Gateway

#### UsageDirect link to heading(usage-1)

You can set the ingress type to Istio, and run the task by following the steps below:
1. In the Installer UI, navigate to **Global Variables**.
2. Set `ingressType` to `istio`.
3. Set `istioInstall` to `true`.
4. If using an existing Gateway, set `istioGatewayName` and `istioGatewayNamespace` to match your existing Gateway, and enable only the **istio-virtualservice** step.
5. Go to **Tasks** and select **IstioInstall**.
6. Click **Start Execution** to apply the changes.
* * *

### GenerateTlsCertsDirect link to heading(generatetlscerts)

This component generates self-signed TLS certificates using the `generate-self-signed-certs.sh` script.

#### InputsDirect link to heading(inputs)

The following inputs supply the files the script needs and control whether the task replaces existing certificates.

Type

`root_ca_key`

file

Root CA private key \(PEM\)

`root_ca_cert`

Root CA certificate \(PEM\)

`csr_conf_file`

CSR configuration file

`overwrite`

string \(`true`/`false`\)

Overwrite existing server key, CSR, and cert. Default: `false`

#### UsageDirect link to heading(usage-2)

You can upload the required files, and then run the task by following the steps below:
1. In the Installer UI, navigate to **Global Variables**.
2. Upload `root_ca_key`, `root_ca_cert`, and `csr_conf_file` if not already present.
3. Set `overwrite` to `true` if regenerating existing certs.
4. Go to **Tasks** and select **GenerateTlsCerts**.
5. Click **Start Execution** to apply the changes.
* * *

### InstallHarnessDelegateDirect link to heading(installharnessdelegate)

This component installs the Harness Delegate via Helm chart from the platform's own chart repository.

#### InputsDirect link to heading(inputs-1)

The following inputs identify your account and name the delegate.

`delegateToken`
Delegate access token \(sensitive\)

`delegateName`

`helm-delegate`

Name for the delegate

`accountId`
Harness account ID

#### FunctionalityDirect link to heading(functionality)

The task performs the following operations in order:
1. Adds the Helm repo from `https://<DNS>/storage/harness-download/delegate-helm-chart/`.
2. Creates the `harness-delegate` namespace.
3. Installs the `harness-delegate-ng` chart with the provided credentials.

#### UsageDirect link to heading(usage-3)

You can supply the delegate credentials, and then run the task by following the steps below:
1. In the Installer UI, navigate to **Global Variables**.
2. Set `delegateToken`, `delegateName`, and `accountId`.
3. Go to **Tasks** and select **InstallHarnessDelegate**.
4. Click **Start Execution** to apply the changes.
* * *

### LicenseUpdateDirect link to heading(licenseupdate)

This component patches the `ng-manager` deployment with a new `SMP_LICENSE` environment variable and waits for rollout to complete \(timeout: 10m\).

#### UsageDirect link to heading(usage-4)

Replace the license string, and then run the task.
1. In the Installer UI, navigate to **Global Variables**.
2. Update the `harnessLicense` variable with the new license string.
3. Go to **Tasks** and select **LicenseUpdate**.
4. Click **Start Execution** to apply the changes.
* * *

### UpdateFeatureFlagsDirect link to heading(updatefeatureflags)

This component updates the Harness feature flags configmap by running the `update-features-cm.sh` script, then waits for the `harness-manager` deployment rollout \(timeout: 10m\).

The `additionalFeatureFlags` input accepts a newline-separated list of feature flags.

#### UsageDirect link to heading(usage-5)

You can set the feature flags you want, then run the task by following the steps below:
1. In the Installer UI, navigate to **Global Variables**.
2. Update the `additionalFeatureFlags` variable with the desired feature flags \(newline-separated\).
3. Go to **Tasks** and select **UpdateFeatureFlags**.
4. Click **Start Execution** to apply the changes.