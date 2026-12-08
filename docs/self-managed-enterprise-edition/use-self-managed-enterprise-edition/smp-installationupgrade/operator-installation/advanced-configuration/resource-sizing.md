---
title: "resource-sizing"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/resource-sizing.md
depth: 5
in_degree: 4
out_degree: 4
images_b64: 0
---
### Default valuesDirect link to heading(default-values)

Two keys control sizing, one for the operator container and one for the satellite pod.
- `resources` applies to the main operator container used by the installer StatefulSet \(and manager Deployment mode\).
- `satellite.resources` applies to the satellite DaemonSet pod that runs on cluster nodes.

```
resources:
 requests:
  cpu: 100m
  memory: 256Mi
 limits:
  cpu: 500m
  memory: 1Gi

satellite:
 resources:
  requests:
   cpu: 100m
   memory: 200Mi
  limits:
   cpu: "1"
   memory: 200Mi
```
* * *

### Resize the allocationsDirect link to heading(resize-the-allocations)

Resize only if there is a recommendation from the Harness SMP team. The following examples increase the allocations for both the operator and the satellite. Select the tab that matches your installation method.

Add the following to `override.yaml` to increase resources for both the installer and the satellite:

Pass the equivalent values with `--pi-set` on the install command:

Start with the defaults, then resize gradually based on observed usage.
* * *

### Before you beginDirect link to heading(before-you-begin)

Deploy the SMP Operator before you resize its CPU and memory allocations.

### Related articlesDirect link to heading(related-articles)

For related reading, see the following:
- [Pod security context](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/pod-security-context.md): Set the user and group IDs the containers run as.
- [CLI reference](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/cli-reference.md): Installation parameters for the helm and clustermgr flows.
- [Kubernetes cluster requirements](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/prerequisites/kubernetes-cluster-requirements.md): Cluster capacity to confirm before you install.

### TroubleshootingDirect link to heading(troubleshooting)

If the operator or satellite pod is evicted or OOMKilled, increase the `memory` limit for the affected component and confirm the node has enough allocatable capacity.

| [Previous Pod Security Context](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/pod-security-context.md) | [Next Monitoring](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/monitoring.md) |

Last updated 1 month ago

Was this helpful?
```
resources:
 requests:
  cpu: 250m
  memory: 512Mi
 limits:
  cpu: "1"
  memory: 2Gi

satellite:
 resources:
  requests:
   cpu: 250m
   memory: 256Mi
  limits:
   cpu: "1"
   memory: 512Mi
```
```bash
--pi-set resources.requests.cpu=250m \
--pi-set resources.requests.memory=512Mi \
--pi-set resources.limits.cpu=1 \
--pi-set resources.limits.memory=2Gi \
--pi-set satellite.resources.requests.cpu=250m \
--pi-set satellite.resources.requests.memory=256Mi \
--pi-set satellite.resources.limits.cpu=1 \
--pi-set satellite.resources.limits.memory=512Mi
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The installer sets CPU and memory requests and limits for the operator container and the satellite pod. Resize these values only if there is a recommendation from the Harness SMP team.