---
title: "releases"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/releases.md
depth: 4
in_degree: 4
out_degree: 2
images_b64: 0
---
## ReleasesDirect link to heading(releases)

Component

Version

**Platform Installer**

`1.0.12`

**Workflow**

Mirrors the Harness SMP version
* * *

## Release artifactsDirect link to heading(release-artifacts)

All artifacts are published to the `harness/helm-charts` GitHub repository.

### Platform InstallerDirect link to heading(platform-installer)

Current release: `platform-installer-1.0.12`
- `platform-installer-1.0.12.tgz` — Helm chart

### WorkflowDirect link to heading(workflow)

Each workflow release bundles:
- `workflow-<version>.tgz` — workflow bundle
- `harness-clustermgr-<version>-linux-amd64.tgz` — ClusterMgr CLI
- `platform-installer-<version>.tgz` — Operator Helm chart

### Docker imagesDirect link to heading(docker-images)

Image

Tag alignment

`docker.io/harnesssecure/platform-installer-min`

Platform Installer version \(e.g., `1.0.12`\)

`docker.io/harnesssecure/tiw-airgap`

Harness SMP version \(e.g., `0.48.3`\)

| [Previous Troubleshooting](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/troubleshooting.md) | [Next Advanced Configuration](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/advanced-configuration.md) |

Last updated 6 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.