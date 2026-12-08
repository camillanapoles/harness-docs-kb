---
title: "infrastructure-settings"
path: /resilience-testing/chaos-testing/infrastructure/kubernetes/infrastructure-settings.md
depth: 4
in_degree: 5
out_degree: 5
images_b64: 0
---
## What you will learnDirect link to heading(what-you-will-learn)
- What each section of the Settings panel controls.
- Which settings are required and which are optional.\* Where to go for the in-depth mTLS and proxy setup.
* * *

## Where to find these settingsDirect link to heading(where-to-find-these-settings)

To open the Settings panel on an existing infrastructure:
1. Go to **Resilience Testing** > **Project Settings**, then select **Resilience Test Infrastructures** under **Resilience Testing Settings**.
2. Select the **Kubernetes \(Harness Infrastructure\)** tab.
3. Click the **More** icon on the infrastructure row, then select **Edit**. Clicking the infrastructure name opens the same panel in read-only mode, with **Save** disabled.
4. On the **Overview** tab, the **Settings** panel is on the right. Expand each section described below to configure it.
5. Click **Save** to apply changes.

The same panel also appears during the create flow. Go to [Dedicated delegate approach](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/dedicated-delegate.md) or [Centralized delegate approach](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/centralized-delegate.md) for the full create steps.

**YAML MODE**

The infrastructure detail page has a **YAML** tab next to **Overview**. It shows the same settings as raw YAML, which you can edit directly or commit to Git.
* * *

## General settingsDirect link to heading(general-settings)

Setting

Required

Description

**Enable AI**

No

Allow Harness AI to provide tailored recommendations for chaos experiments and system vulnerabilities. Off by default.

**Namespace**

Yes

The namespace where the chaos runner and helper pods deploy. The service account you reference must exist in this namespace.

**Use static name for configmap and secret**

Give the generated ConfigMap and Secret fixed names instead of generated ones. Enable this when a GitOps or policy workflow needs to reference them by a predictable name, and for **GKE Autopilot** clusters.

**Enable Persistent Helper DaemonSet**

Inject faults through a helper on every node instead of a new helper pod per run. Off by default. Go to to configure it.
* * *

## Persistent helper DaemonSetDirect link to heading(persistent-helper-daemonset)

Turn on **Enable Persistent Helper DaemonSet** to deploy a helper DaemonSet in the execution plane. Experiments then call the DaemonSet's HTTP API to inject faults, instead of creating transient helper pods on every run. The trade-off is a helper pod that stays running on every node between experiments. The DaemonSet inherits the infrastructure's settings and .

The toggle reveals the node paths the helper uses. Change them only when your nodes use a runtime or host paths other than the `containerd` defaults shown as placeholders.

Field

Placeholder

**Container runtime**

`containerd`

**CRI socket path**

`/run/containerd/containerd.sock`

**sysfs mount path**

`/sys`

**Network namespace path**

`/var/run/netns`
* * *

## SecurityDirect link to heading(security)

Controls the identity and TLS behavior of the chaos runner.

**Use this Service Account**

The Kubernetes service account the chaos runner uses. It must exist in the target namespace and carry the RBAC the faults need. Go to [Cluster permissions](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/permissions.md) for the required `ClusterRole` and `Role` definitions.

**Skip SSL Certificate Validation**

Skip TLS verification on calls to the Harness control plane. Use only for testing against a cluster with self-signed certificates. Leave off in production.
* * *

## Priority classDirect link to heading(priority-class)

Set the Kubernetes `priorityClassName` for the chaos infrastructure pods, for example `high-priority`. The class must already exist in the target cluster. Leave it empty to use the cluster default. Set it when you need chaos pods to survive node pressure and preemption.

Experiment and helper pods inherit this value unless a fault sets its own `spec.chaos.kubernetes.priorityClassName`.
* * *

## Security contextDirect link to heading(security-context)

Sets the pod-level `securityContext` for the chaos runner. Leave both fields empty to use the image defaults.

**Run as user**

The UID the runner container runs as, for example `2000`. Set this when your cluster enforces a non-root UID through Pod Security Admission or an equivalent policy.

**Run as group**

The GID the runner container runs as, for example `2000`.
* * *

## mTLSDirect link to heading(mtls)

Add mutual TLS on top of the default Harness token authentication. All fields are optional and left empty unless your cluster routes traffic through an mTLS endpoint.

**Agent URL**

The mTLS endpoint the runner connects to, for example `https://agent.url`.

**Certificate Secret Name**

The Kubernetes secret that holds the client certificate and key.

**Certificate Path**

Path to the client certificate inside the mounted secret, for example `crt.crt`.

**Certificate Key Path**

Path to the client key inside the mounted secret, for example `key.crt`.

Go to to set up the secret and endpoint end to end.
* * *

## ProxyDirect link to heading(proxy)

Route the runner's outbound traffic through a proxy when the cluster cannot reach the Harness control plane directly. All fields are optional.

**Proxy URL**

The proxy endpoint for Harness control-plane traffic, for example `https://proxy.url`.

**HTTP**

Value for the `HTTP_PROXY` environment variable.

**HTTPS**

Value for the `HTTPS_PROXY` environment variable.

**No Proxy**

Comma-separated list of hosts that bypass the proxy. Include the in-cluster `kubernetes` service so intra-cluster traffic is not proxied.

Go to for proxy and Harness Network Proxy \(HNP\) details.
* * *

## Pod scheduling and shapeDirect link to heading(scheduling-and-pod-shape)

These sections shape how the chaos runner pods are scheduled and what they mount. Each is a toggle that reveals the corresponding fields when enabled, and all default to off.

Section

Toggle

**Topology**

**Add NodeSelector in RT Infrastructure deployment**

Pin the runner to nodes that match the given labels. Select **Inherit to Helper** on a key to apply it to helper pods and the persistent helper DaemonSet.

**Add Toleration in RT Infrastructure deployment**

Let the runner schedule onto tainted nodes. Select **Inherit to Helper** on a toleration to apply it to helper pods and the persistent helper DaemonSet.

**Volumes**

**Add Volumes in RT Infrastructure deployment**

Attach extra volumes to the runner pods.

**Add VolumeMounts in RT Infrastructure deployment**

Mount the attached volumes into the runner container.

**Labels and Annotations**

**Add Labels in RT Infrastructure deployment**

Apply custom labels to the runner pods.

**Add Annotations in RT Infrastructure deployment**

Apply custom annotations to the runner pods.

**Env**

**Add Envs in RT Infrastructure deployment**

Inject extra environment variables into the runner container.

**Containers**

**Add InitContainers and Sidecars in RT Infrastructure deployment**

Add init containers or sidecars alongside the runner.
* * *

## Resource requirementsDirect link to heading(resource-requirements)

Enable **Set CPU and Memory resource limits and requests** to override the default runner resource footprint. Go to for the default requests and limits and the helper pod footprint.
* * *

## Image registryDirect link to heading(image-registry)

By default the chaos runner pulls images using the values inherited from **Project Settings** \(for example, server `docker.io`, account `harness`, type `Public`\).

**Add custom Image Registry values to your infrastructure**

Override the inherited registry for this infrastructure only.

**Use custom images**

Point the runner at your own mirrored chaos images. Enable this in air-gapped or registry-restricted clusters.
* * *

## Frequently asked questionsDirect link to heading(frequently-asked-questions)

Where do I set node affinity or a node selector for helper pods?

Under **Pod scheduling and shape**, enable **Add NodeSelector in RT Infrastructure deployment** to pin the chaos runner to nodes that match the labels. To apply a key to helper pods and the persistent helper DaemonSet as well, select **Inherit to Helper** on its row. **Add Toleration in RT Infrastructure deployment** has the same option. There is no node affinity setting for helper pods.

Can I turn off an inline repository when I create an infrastructure?

The settings on this page do not include a control to disable an inline repository.

## Related conceptsDirect link to heading(related-concepts)
- [Dedicated delegate approach](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/dedicated-delegate.md): install flow that exposes this panel.
- [Network configuration](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/network-config.md): full mTLS and proxy setup.
- [Cluster permissions](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/permissions.md): RBAC the service account needs.

## TroubleshootingDirect link to heading(troubleshooting)

Save is disabled on the Settings panel

Clicking the infrastructure name opens the panel in read-only mode, with **Save** disabled. Click the **More** icon on the infrastructure row, then select **Edit** to open the panel in edit mode.

The chaos runner cannot use the configured service account

The service account in **Use this Service Account** must exist in the namespace set in **Namespace**, and it must carry the RBAC the faults need. Create the service account in that namespace, or change **Namespace** to the one that holds it. Go to [Cluster permissions](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/permissions.md) to get the required `ClusterRole` and `Role` definitions.

Chaos pods do not start after I set a priority class

The priority class must already exist in the target cluster. Create the `PriorityClass` in the cluster first, or clear the field to use the cluster default.

| [Previous Centralized delegate approach](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/centralized-delegate.md) | [Next OpenShift](../../../../resilience-testing/chaos-testing/infrastructure/kubernetes/openshift.md) |

Last updated 1 month ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The **Settings** panel appears when you create or edit a **Kubernetes \(Harness Infrastructure\)** chaos infrastructure. It controls where the chaos runner deploys, which identity it runs as, how it reaches the Harness control plane, and how its pods are scheduled and shaped. Every setting has a working default, so you configure only what your cluster requires.