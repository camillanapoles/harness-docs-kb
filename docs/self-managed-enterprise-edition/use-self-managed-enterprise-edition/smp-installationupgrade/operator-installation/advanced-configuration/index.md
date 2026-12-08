---
title: "index"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/index.md
depth: 5
in_degree: 4
out_degree: 6
images_b64: 0
---
### Configuration topicsDirect link to heading(configuration-topics)

Each topic lists the default values the installer applies and shows how to override them with either Helm or clustermgr.
- [Pod security context](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/pod-security-context.md): Change the user and group IDs the containers run as, if the defaults do not meet your organization's security policies.
- [Resource sizing](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/resource-sizing.md): Review the default CPU and memory requests and limits, and resize them if there is a recommendation from the Harness SMP team.
* * *

### Before you beginDirect link to heading(before-you-begin)

Deploy the SMP Operator before you tune the security context and resource sizing settings below.

### Related articlesDirect link to heading(related-articles)

For related reading, see the following:
- [CLI reference](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/cli-reference.md): Installation parameters for the helm and clustermgr flows.
- [Installation](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/index.md): Deploy the operator before you tune these settings.
- [Upgrade](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/upgrade.md): Upgrade an existing SMP Operator installation.

### TroubleshootingDirect link to heading(troubleshooting)

If an override value does not take effect, confirm it is set under the correct top-level key \(`podSecurityContext`, `containerSecurityContext`, `resources`, or `satellite.resources`\) and re-run your install or upgrade command.

| [Previous Advanced Configuration](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration.md) | [Next Pod Security Context](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/pod-security-context.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

This topic covers the security context and resource sizing settings for the Harness SMP Operator. The installer applies a default value for each of them, and you override the defaults through the same `override.yaml` file or `clustermgr` flags you use to install.