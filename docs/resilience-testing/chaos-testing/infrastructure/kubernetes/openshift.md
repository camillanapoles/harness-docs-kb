---
title: "To mount the socket path directory in the helper pod."
path: /resilience-testing/chaos-testing/infrastructure/kubernetes/openshift.md
depth: 4
in_degree: 1
out_degree: 7
images_b64: 0
---
# To mount the socket path directory in the helper pod.
allowHostDirVolumePlugin: true
allowHostIPC: false
allowHostNetwork: true
# To run fault injection on a target container using the pid namespace.
# Used in stress, network, dns, and http experiments.
allowHostPID: true
allowHostPorts: false
allowPrivilegeEscalation: true
# To run privileged modules in dns, stress, and network chaos.
allowPrivilegedContainer: true
# NET_ADMIN + SYS_ADMIN: used in network chaos experiments to run `tc`
# inside the target container's network namespace.
# SYS_ADMIN: used in stress chaos for cgroup operations.
allowedCapabilities:
 - NET_ADMIN
 - SYS_ADMIN
defaultAddCapabilities: null
fsGroup:
type: MustRunAs
groups: []
metadata:
name: litmus-scc
priority: null
readOnlyRootFilesystem: false
requiredDropCapabilities: null
runAsUser:
type: RunAsAny
seLinuxContext:
type: MustRunAs
supplementalGroups:
type: RunAsAny
users: []
volumes:
 - configMap
 - downwardAPI
 - emptyDir
 - hostPath
 - persistentVolumeClaim
 - projected
 - secret
```
```bash
oc apply -f litmus-scc.yaml
```
```
securitycontextconstraints.security.openshift.io/litmus-scc created
```
```bash
oc adm policy add-scc-to-user litmus-scc \

-z <SERVICE-ACCOUNT-NAME> \

--as system:admin \

-n <CHAOS-NAMESPACE>
```
```
clusterrole.rbac.authorization.k8s.io/system:openshift:scc:litmus-scc added: ["<SERVICE-ACCOUNT-NAME>"]
```
```bash
oc get scc litmus-scc -o yaml | grep -A 2 'users:'
```
```bash
oc debug node/<NODE-NAME> -- chroot /host ls -l /run/crio/crio.sock
```
```
env:
 - name: CONTAINER_RUNTIME
value: crio
 - name: SOCKET_PATH
value: /run/crio/crio.sock
 - name: SET_HELPER_DATA
value: "false"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

OpenShift runs the same Delegate-Driven Chaos Runner \(DDCR\) as any other Kubernetes target, but adds two product-level requirements:
- The chaos service account must be bound to a **Security Context Constraint \(SCC\)** that allows host PID, host network, and the privileged operations that stress, network, DNS, and HTTP faults rely on.
- Faults that interact with the container runtime must be told to use **CRI-O** instead of `containerd` or `docker`.

This page covers the SCC manifest, how to bind it to the chaos service account, and the CRI-O fault tunables. Use it on top of the standard install instructions for either the [Dedicated delegate](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/dedicated-delegate.md) or [Centralized delegate](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/centralized-delegate.md) approach.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **OpenShift cluster** with `oc` configured against it. The SCC binding command runs as `system:admin`. Tested against OpenShift 4.x; the SCC API is `security.openshift.io/v1`.
- **Harness Delegate** installed by your standard install flow \(dedicated or centralized\). Go to [Set up Kubernetes infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes.md) for the platform-agnostic steps.
- **The chaos service account already exists.** Either it is the Delegate's own service account \(dedicated install\) or the service account behind your Kubernetes connector \(centralized install\). Go to [Cluster permissions](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/permissions.md) for the standard RBAC.

**SCOPE DOWN IF YOU ONLY RUN POD-LEVEL CHAOS**

The SCC below grants every privilege the full Harness chaos fault catalog needs. If your account only runs pod-level faults such as `pod-delete`, `pod-cpu-hog-exec`, or `pod-memory-hog-exec`, you can drop `allowHostPID`, `allowHostNetwork`, the `NET_ADMIN` and `SYS_ADMIN` capabilities, and `allowPrivilegedContainer` from the manifest. Go to to see which fault category each privilege unlocks.
* * *

## Step 1. Create the chaos namespaceDirect link to heading(step-1-create-the-chaos-namespace)

Pick a namespace for the chaos runner. The examples below use `hce`, but any namespace works as long as the chaos service account lives there.

```
oc create ns hce
```
If the chaos service account is in a namespace that already exists \(for example `harness-delegate-ng` for the dedicated delegate install\), skip this step.
* * *

## Step 2. Apply the Litmus SCCDirect link to heading(step-2-apply-the-litmus-scc)

The Security Context Constraint below grants the privileges chaos needs to run network, stress, DNS, and HTTP faults on OpenShift.

### What this SCC grants and whyDirect link to heading(what-this-scc-grants-and-why)

SCC field

Why chaos needs it

Affected fault categories

`allowHostDirVolumePlugin: true`

Mount the container runtime socket \(`/run/crio/crio.sock`\) into the helper pod.

`pod-network-*`, `pod-stress-*`, `pod-dns-*`, `pod-http-*`

`allowHostNetwork: true`

Resolve target container interfaces from the host network namespace.

`pod-network-*`, `pod-dns-*`, `pod-http-*`

`allowHostPID: true`

Enter the target container's PID namespace to inject the fault.

`allowPrivilegeEscalation: true` and `allowPrivilegedContainer: true`

Run `tc`, `iptables`, and cgroup mutations inside the target's namespaces.

`pod-network-*`, `pod-stress-*`, `pod-dns-*`

`allowedCapabilities: [NET_ADMIN, SYS_ADMIN]`

`NET_ADMIN` for `tc` and `iptables` rules; `SYS_ADMIN` for cgroup operations.

`pod-network-*` \(NET\_ADMIN\), `pod-stress-*` \(SYS\_ADMIN\)

`runAsUser.type: RunAsAny`

Helper pod starts as root to mount the runtime socket; drops privileges immediately after.

All runtime-touching faults

Pod-only faults \(`pod-delete`, `pod-autoscaler`, `pod-io-stress`\) only need the default `restricted-v2` SCC and can skip this manifest.

Save the manifest as `litmus-scc.yaml` and apply it:

Expected output:
* * *

## Step 3. Bind the SCC to the chaos service accountDirect link to heading(step-3-bind-the-scc-to-the-chaos-service-account)

Bind `litmus-scc` to the chaos service account in the namespace you chose. Replace `<SERVICE-ACCOUNT-NAME>` and `<CHAOS-NAMESPACE>` to match your install:

Install topology

`<SERVICE-ACCOUNT-NAME>`

`<CHAOS-NAMESPACE>`

Dedicated delegate \(Delegate inside the target cluster\)

The Delegate's service account, for example `chaos-delegate`

The Delegate's namespace, for example `harness-delegate-ng`

Centralized delegate \(Delegate outside the target cluster\)

The connector's service account, for example `chaos-sa`

The chaos namespace on the target cluster, for example `harness-delegate-chaos`
* * *

## Step 4. Verify the bindingDirect link to heading(step-4-verify-the-binding)

Confirm the binding took effect:

The chaos service account should be listed under `users:`. If it is missing, re-run the `add-scc-to-user` command with the correct `-z` and `-n` values.
* * *

## Step 5. Set CRI-O fault tunablesDirect link to heading(step-5-set-cri-o-fault-tunables)

OpenShift uses CRI-O instead of `containerd` or `docker`. Faults that touch the container runtime \(network, stress, DNS, HTTP\) read three environment variables to pick the right socket.

Before configuring the fault, confirm the CRI-O socket exists on the nodes where the helper pod will run:

The command should return a non-empty path with a `socket` file type. If the socket is missing, the node is not running CRI-O and the fault will fail with `failed to connect to runtime socket`.

Then set the three environment variables on the relevant faults before executing experiments:

Apply the env block under `spec.experiments[].spec.components.env` in the experiment YAML, or set the same three keys in the UI fault tunables. If you skip this step, the fault either fails to find the container runtime or operates against the wrong socket.
* * *

## Verify the install with a smoke testDirect link to heading(verify-the-install-with-a-smoke-test)

Run a pod-level fault first \(no SCC privileges required\) to confirm the chaos service account, Delegate, and runner are all wired up. A `pod-delete` against a non-critical workload is the fastest check. Once that passes, run a `pod-network-latency` against the same workload to confirm the SCC binding and CRI-O tunables took effect. Go to [Get started with Chaos](../../../../resilience-testing/chaos-testing/get-started.md) to walk through the experiment creation flow.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

An OpenShift chaos fault fails with "failed to connect to runtime socket"

The fault cannot find the CRI-O socket. Confirm `/run/crio/crio.sock` exists on the node that runs the helper pod, as described in Step 5, and set `CONTAINER_RUNTIME`, `SOCKET_PATH`, and `SET_HELPER_DATA` on the fault before you run the experiment.

Pod delete passes on OpenShift but network, stress, DNS, or HTTP faults fail

Pod-level faults need no SCC privileges, so a passing `pod-delete` only proves the Delegate and runner are wired up. The privileged faults need `litmus-scc` bound to the chaos service account. Run the check in Step 4, and if the service account is not listed under `users:`, re-run `oc adm policy add-scc-to-user` with the correct `-z` and `-n` values.
* * *

## Next stepsDirect link to heading(next-steps)
- [Cluster permissions](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/permissions.md): standard chaos RBAC reference; OpenShift uses the same `ClusterRole` and `Role` manifests.
- [Dedicated delegate approach](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/dedicated-delegate.md): install the Delegate inside the OpenShift cluster.
- [Centralized delegate approach](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/centralized-delegate.md): orchestrate OpenShift from a Delegate on a separate cluster.

| [Previous Infrastructure settings](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/infrastructure-settings.md) | [Next Network configuration](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/network-config.md) |

Last updated 1 month ago

Was this helpful?
```
apiVersion: security.openshift.io/v1
kind: SecurityContextConstraints