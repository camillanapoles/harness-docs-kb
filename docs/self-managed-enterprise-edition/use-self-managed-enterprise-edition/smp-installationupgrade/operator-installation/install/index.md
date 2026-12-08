---
title: "index"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/index.md
depth: 5
in_degree: 4
out_degree: 11
images_b64: 0
---
### Installation methodsDirect link to heading(installation-methods)

Both methods deploy the same underlying Helm chart, so select the one that fits your operational workflow.
- **helm**: Use the `platform-installer` Helm chart directly with `helm install`.
- **clustermgr**: Use the `clustermgr` CLI, which bootstraps the Helm chart for you.

Go to [Prerequisites](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/index.md) for details on cluster sizing, storage class, registry access, DNS, and TLS certificate requirements.

**TOOLING**

If you install with Helm, install `kubectl` and `helm` and configure `kubectl` with cluster admin access. The clustermgr package bundles both tools.
* * *

### Installation pathsDirect link to heading(installation-paths)

The install guide covers the full deployment with either Helm or clustermgr. The remaining topics apply to specific environments: use the air-gapped topic if your cluster has no internet access, the discovery topic if you already run Harness SMP and want the operator to discover it, and the FIPS topic if you deploy in a regulated environment. The post-installation checks confirm that the deployment succeeded.
- [Install with the SMP Operator](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/install-with-smp-operator.md): Deploy the Harness Platform with Helm or clustermgr, using either Nginx or Istio ingress.
- [Air-gapped installation](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/install-in-an-air-gapped-environment.md): Mirror images to a private registry and install offline.
- [Discovery](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/discovery.md): Extract configuration from an existing Harness SMP installation so the operator discovers it.
- [FIPS-compliant installation](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/fips-compliant-installation.md): Configure Istio components to enforce FIPS cryptographic standards.
- [Post-installation checks](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/post-installation-checks.md): Verify that the operator deployed successfully.
* * *

### TroubleshootingDirect link to heading(troubleshooting)

If the installation fails or does not complete as expected, go to [Troubleshooting and support](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/troubleshooting.md) to diagnose and resolve the issue.
* * *

### Next stepsDirect link to heading(next-steps)

After the installation completes and your checks pass, tune the deployment and look up the parameters you used.
- [CLI reference](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/cli-reference.md): Review the complete `helm` and `clustermgr` parameter reference.
- [Advanced configuration](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/index.md): Tune resource sizing and pod security context.
- [Upgrade](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/upgrade.md): Upgrade an existing SMP Operator installation.

| [Previous Install](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install.md) | [Next Deploy Harness SMP Operator](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/install-with-smp-operator.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic covers how you install the Harness SMP Operator into an existing Kubernetes cluster. You can deploy it with either Helm, using the `platform-installer` Helm chart directly, or with the clustermgr CLI.