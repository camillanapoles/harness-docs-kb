---
title: "harness.io/skip-file-for-deploy"
path: /continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply.md
depth: 4
in_degree: 12
out_degree: 8
images_b64: 0
---
# harness.io/skip-file-for-deploy
```
---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Kubernetes Apply step applies manifests to a Kubernetes cluster using `kubectl apply`. It does not use release tracking or automatic rollback. Use it for Jobs, ConfigMaps, or supporting resources that do not need a rolling deployment strategy.

**Step Template ID:** `k8sApplyStep`

**Step YAML**

The following is the relevant portion of a pipeline YAML that uses the Kubernetes Apply step:

```
- name: Kubernetes Apply
id: k8sApplyStep
deploy:
uses: k8sApplyStep
```
To skip the dry run and enable server-side apply:

```
- name: Kubernetes Apply
id: k8sApplyStep
deploy:
uses: k8sApplyStep
with:
skip_dry_run: "true"
server_side_apply: "true"
```bash
**NO AUTOMATIC ROLLBACK**

If the step fails, the pipeline follows the failure strategy you configure but does not automatically roll back applied resources. Add a rollback step manually if your stage requires it.
* * *

### Before you beginDirect link to heading(before-you-begin)

Before you configure the step, make sure you have the following in place:
- **A Kubernetes service:** Go [Kubernetes services](../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/kubernetes-services.md) to set up service manifests and an artifact source.
- **A Kubernetes infrastructure:** Go [Kubernetes infrastructure](../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/kubernetes-infrastructure.md) to connect a cluster and namespace.
- **A Harness delegate in target cluster:** The delegate runs deployment steps in the cluster.
- **Runtime configuration:** Every Kubernetes stage requires a `runtime` block specifying a connector and namespace. Go to understand the required fields.
* * *

### Configure the stepDirect link to heading(configure-the-step)

The following parameters are available on the Kubernetes Apply step.

Parameter

Description

Required

**Name**

Display name for the step in the pipeline.

**Skip Dry Run**

When enabled, skips the `kubectl apply --dry-run` check before applying manifests. Default: `false`.

Optional

**Skip Steady State Check**

When enabled, Harness does not wait for workloads to reach steady state after applying. Default: `false`.

**Manifest Path**

One or more relative paths to the manifest files to apply, derived from the service configuration.

**Kubeconfig Path**

Path to the kubeconfig file, derived from the infrastructure configuration. Default: `${{infra.kube_config_path}}`.

**Namespace**

Target namespace on the cluster. Default: `${{infra.namespace}}`.

**Release Name**

Name for this release. Default: `${{infra.releaseName}}`.

**Command Flags**

Additional flags passed to the `kubectl apply` command, such as `--server-side` or `--force-conflicts`.

**Manifest Output Path**

File path where Harness writes the resolved manifest output.

**Release Number**

Release sequence number. Default: `0`.

**Apply Command Timeout**

Timeout for the kubectl apply command. Default: `5m`.

**Log Level**

Verbosity of step logs. Default: `info`.

**Dry Run Only**

When enabled, runs only the dry run and does not apply manifests to the cluster. Default: `false`.

**Release Pruning**

When enabled, removes resources from a previous release that are no longer in the current manifest. Default: `false`.

**Print Manifests**

When enabled, prints the full resolved manifest to the step log before applying. Default: `false`.

**Server Side Apply**

When enabled, passes `--server-side` to `kubectl apply`. Requires Kubernetes 1.18 or later. Default: `false`.
* * *

#### Add command flagsDirect link to heading(add-command-flags)

To add a command flag:
1. In the step configuration, click **\+ Add** next to **Command Flags**.
2. Enter the flag value.

Common flags include `--server-side`, `--force-conflicts`, and `--validate=strict`. You can also enable server-side apply directly with the **Server Side Apply** toggle, which is equivalent to passing `--server-side` as a command flag.
* * *

### Supported workload typesDirect link to heading(supported-workload-types)

The Kubernetes Apply step supports all Kubernetes workload types, including Jobs. All resources in the specified manifests are applied to the cluster.

The Apply step does not version ConfigMap or Secret objects. Every run overwrites the existing ConfigMap or Secret. If you need versioned ConfigMaps or Secrets, use the Kubernetes Rolling Deploy step instead.

The Apply step uses `kubectl apply` merge semantics. Fields present in the existing cluster object but absent from your new manifest may persist.
* * *

#### Skip a manifest fileDirect link to heading(skip-a-manifest-file)

To prevent Harness from applying a specific file, add this comment at the top of that file:
* * *

### Read the step outputDirect link to heading(read-the-step-output)

The step log shows each resource fetched, validated, and applied to the cluster. After the step runs, the following output variables are available for reference in downstream steps.

Output variable

The release sequence number for this apply.

`managedWorkloads`

Comma-separated list of workloads managed by this apply, e.g. `harness-delegate-ng/Deployment/hello-app`.

`manifest`

Path to the consolidated manifest file written by this step.
* * *

### OpenShift supportDirect link to heading(openshift-support)

When Harness detects OpenShift resources, it automatically switches to the `oc` client instead of `kubectl`. OpenShift resources require a release name to be configured.
* * *

### Advanced settingsDirect link to heading(advanced-settings)

The following advanced settings are available on the Kubernetes Apply step.
- **Timeout duration**: Maximum time the step is allowed to run before being terminated.
- **On failure**: Define what happens if the step fails, such as retry, mark as success, or abort.
- **Strategy**: Configure a looping strategy to run this step over a list of values.
- **Conditional execution**: Run this step only when a specified condition is true.
* * *

### Next stepsDirect link to heading(next-steps)
- Go [Kubernetes Steady State Check](../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-steady-state-check.md) to wait for applied workloads to reach a healthy state.
- Go [Kubernetes Dry Run](../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-dry-run.md) to validate manifests before applying them.
- Go [Kubernetes Diff](../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-diff.md) to compare cluster state with your manifests before applying.
- Go [Failure strategies](../../../../continuous-delivery.md) to configure what happens when the Apply step fails.

| [Previous Blank canvas Kubernetes deployment](../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/rolling/blank-canvas.md) | [Next Kubernetes Canary Deploy](../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-canary-deploy.md) |

Last updated 2 months ago

Was this helpful?
```