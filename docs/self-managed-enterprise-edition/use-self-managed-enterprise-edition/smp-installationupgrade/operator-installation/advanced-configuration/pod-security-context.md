---
title: "pod-security-context"
path: /self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/pod-security-context.md
depth: 5
in_degree: 3
out_degree: 4
images_b64: 0
---
### Default security contextDirect link to heading(default-security-context)

The installer applies the following configuration unless you override it. The containers run as non-root, privilege escalation is disabled, and the `RuntimeDefault` seccomp profile is applied.

```
podSecurityContext:
 runAsUser: 1000
 fsGroup: 1000
 runAsNonRoot: true
 fsGroupChangePolicy: "OnRootMismatch"
 seccompProfile:
  type: RuntimeDefault

containerSecurityContext:
 runAsUser: 1000
 runAsGroup: 1000
 allowPrivilegeEscalation: false
 runAsNonRoot: true
```
* * *

### Customize the security contextDirect link to heading(customize-the-security-context)

Override the default user and group IDs when your security policies require different values. Select the tab that matches your installation method.

Override the default user and group IDs in `override.yaml`:

Pass the user and group IDs as input arguments on the install command:

The command sets the following values:
* * *

### Apply security contextDirect link to heading(apply-security-context)

The security context is applied to multiple components, not to the installer pod alone. The following table lists each component and the context it receives.

Component

Context applied

**Installer pod**

`podSecurityContext` and `containerSecurityContext`

**harness-nginx**

Controller pod and admission webhook patch job

**nfs-provisioner**

Provisioner pod
* * *

### Before you beginDirect link to heading(before-you-begin)

Deploy the SMP Operator before you override its pod and container security context.

### Related articlesDirect link to heading(related-articles)

For related reading, see the following:
- [Resource sizing](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/resource-sizing.md): Default CPU and memory allocations for the operator and satellite.
- [CLI reference](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/cli-reference.md): Installation parameters for the helm and clustermgr flows.
- [Installation](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/install/index.md): Deploy the operator with Helm or clustermgr.

### TroubleshootingDirect link to heading(troubleshooting)

If a pod fails to start after you change the security context, confirm the new `runAsUser` and `fsGroup` values are permitted by your cluster's Pod Security Admission or SCC policies.

| [Previous Advanced Configuration](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/index.md) | [Next Resource Sizing](../../../../../self-managed-enterprise-edition/use-self-managed-enterprise-edition/smp-installationupgrade/operator-installation/advanced-configuration/resource-sizing.md) |

Last updated 1 month ago

Was this helpful?
```
podSecurityContext:
 runAsUser: 65532
 fsGroup: 65532
 runAsNonRoot: true
 fsGroupChangePolicy: "OnRootMismatch"
 seccompProfile:
  type: RuntimeDefault

containerSecurityContext:
 runAsUser: 65532
 runAsGroup: 65532
 allowPrivilegeEscalation: false
 runAsNonRoot: true
```
```bash
./clustermgr install-pi \

 --dns platform.example.com \

 --version 0.43.0 \

 -i runAsUser=65532 \

 -i fsGroup=65532
```
```
podSecurityContext:
 runAsUser: 65532
 fsGroup: 65532

containerSecurityContext:
 runAsUser: 65532
 runAsGroup: 65532
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The pod and container security contexts control the user and group the operator containers run as. The installer sets `runAsUser: 1000` and `fsGroup: 1000` by default, and you can override these values to meet your organization's security policies.