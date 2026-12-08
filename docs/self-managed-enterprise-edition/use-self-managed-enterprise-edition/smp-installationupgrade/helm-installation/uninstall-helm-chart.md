---
title: "uninstall-helm-chart"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/helm-installation/uninstall-helm-chart.md
depth: 4
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

To remove the Kubernetes components associated with the chart and delete the release, uninstall the Helm chart.
- Uninstall and delete the `my-release` deployment:
```
$ helm uninstall my-release -n <namespace>
```
| [Previous Install in an OpenShift environment](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/helm-installation/install-in-openshift.md) | [Next Upgrade the Helm chart](../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/helm-installation/upgrade-helm-chart.md) |

Last updated 1 month ago

Was this helpful?