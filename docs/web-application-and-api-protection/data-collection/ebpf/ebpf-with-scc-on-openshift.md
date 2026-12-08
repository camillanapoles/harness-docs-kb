---
title: "Source: traceable-agent-scc.yaml"
path: /web-application-and-api-protection/data-collection/ebpf/ebpf-with-scc-on-openshift.md
depth: 3
in_degree: 2
out_degree: 3
images_b64: 0
---
# Source: traceable-agent-scc.yaml
kind: SecurityContextConstraints
apiVersion: security.openshift.io/v1
metadata:
name: traceable-agent-scc
namespace: traceableai
labels:
app.kubernetes.io/name: traceable-agent
app.kubernetes.io/instance: traceableai
allowPrivilegedContainer: false
allowPrivilegeEscalation: false
allowHostDirVolumePlugin: true
allowHostIPC: true
allowHostNetwork: true
allowHostPID: true
allowHostPorts: true
readOnlyRootFilesystem: false
runAsUser:
type: RunAsAny
seLinuxContext:
type: RunAsAny
fsGroup:
type: RunAsAny
groups:
  - system:nodes
supplementalGroups:
type: RunAsAny
users:
  - system:serviceaccount:traceableai:traceable-agent-ebpf-service-account 
volumes:
  - configMap
  - secret
  - emptyDir
  - hostPath
  - projected
allowedCapabilities:
  - IPC_LOCK
  - SYS_ADMIN
  - SYS_CHROOT
  - SYS_RESOURCE
  - SYS_PTRACE
  - SETFCAP
requiredDropCapabilities:
  - DAC_READ_SEARCH
  - LINUX_IMMUTABLE
  - NET_BROADCAST
  - NET_ADMIN
  - NET_RAW
  - IPC_OWNER
  - SYS_MODULE
  - SYS_RAWIO
  - SYS_PACCT
  - SYS_BOOT
  - SYS_NICE
  - SYS_TIME
  - SYS_TTY_CONFIG
  - MKNOD
  - LEASE
  - AUDIT_WRITE
  - AUDIT_CONTROL
  - MAC_OVERRIDE
  - MAC_ADMIN
  - SYSLOG
  - WAKE_ALARM
  - BLOCK_SUSPEND
  - AUDIT_READ
  - PERFMON
  - BPF
```
If you have configured `ebpf_run_as_privileged=true` in the Terraform variables while deploying the Traceable Platform agent, then configure the following two variables also in the YAML file:
- `allowPrivilegedContainer: true`
- `allowPrivilegeEscalation: true`

Setting `allowPrivilegedContainer` and `allowPrivilegeEscalation` to `true` gives a pod higher privileges and allows it to perform operations that are otherwise restricted. Go to [About Security Context Constraints](https://docs.openshift.com/container-platform/4.8/authentication/managing-security-context-constraints.md#security-context-constraints-about_configuring-internal-oauth) for details.

Enter the following command to apply the manifest:

| [Previous Install eBPF using script](../../../web-application-and-api-protection/data-collection/ebpf/install-ebpf-using-script.md) | [Next eBPF deployment using the Harness CD pipeline](../../../web-application-and-api-protection/data-collection/ebpf/ebpf-deployment-using-the-harness-cd-pipeline.md) |

Last updated 1 month ago

Was this helpful?

```
kubectl apply -f traceable-agent-scc.yaml
```
---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Red Hat's OpenShift is a cloud development Platform as a Service \(Paas\) Kubernetes platform that helps developers to build applications. It offers automated installation, upgrades, and life cycle management throughout the container stack, that is, the operating system, Kubernetes, and cluster services, and application. The topic provides Helm and Terraform values for Traceable's eBPF agent with OpenShift's Security context constraints \(SCC\). SCC allows administrators to control permissions for pods. Go to [Managing Security Context Constraints](https://docs.openshift.com/container-platform/3.11/admin_guide/manage_scc.md) to learn about Security Context Constraint.

Before you proceed to configure Helm or Terraform values for SCC in OpenShift environment, make sure that Traceable's eBPF agent is already installed. Go to [eBPF](../../../web-application-and-api-protection/data-collection/ebpf/ebpf.md) to learn about deployment.

The following table provides Helm and Terraform values for SCC on OpenShift.

Helm value

Terraform variable

Type

Default value

Description

`ebpf_se_linux_options_enabled`

`bool`

`false`

This enables `SELinuxOptions` in eBPF container security context.

`ebpf_se_linux_options_role`

`string`

"`system_r`"

Sets `SELinuxOptions` role.

`ebpf_se_linux_options_type`

"`spc_t`"

Sets `SELinuxOptions` type.

`ebpf_se_linux_options_user`

"`system_u`"

Sets `SELinuxOptions` user.

`ebpfOpenshiftSCC`
Creates Traceable security context constraint \(recommended for OpenShift deployments\).

#### Create Traceable security context constraint \(SCC\) for Terraform deploymentsDirect link to heading(create-traceable-security-context-constraint-scc-for-terraform-deployments)

As mentioned in the table above, there is no option to create Traceable security context constraint if you are using Terraform for deploying eBPF solution in an OpenShift environment. In such a case, use the following `yaml` file to create the security context constraint.

```