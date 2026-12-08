---
title: "k8s-rollout"
path: /continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-rollout.md
depth: 5
in_degree: 6
out_degree: 7
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Before you configure the step, make sure you have the following in place:
- **A Kubernetes service:** Go to [Kubernetes services](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/kubernetes-services.md) to set up service manifests and an artifact source.
- **A Kubernetes infrastructure:** Go to [Kubernetes infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/kubernetes-infrastructure.md) to connect a cluster and namespace.
- **A Harness delegate in the target cluster:** The delegate runs deployment steps in the cluster.
- **Runtime configuration:** Every Kubernetes stage requires a `runtime` block specifying a connector and namespace. Go to to understand the required fields.
* * *

### Add the Kubernetes Rollout stepDirect link to heading(add-the-kubernetes-rollout-step)

To add the step:
1. In your pipeline, go to the Kubernetes stage.
2. Click **\+ Add Step** in the **Execution** section.
3. Search for **Kubernetes Rollout** and select it.
4. Configure the step parameters described below.
5. Click **Apply Changes**.
* * *

### Configure the stepDirect link to heading(configure-the-step)

The following parameters are available on the Kubernetes Rollout step.

Parameter

Description

Required

**Name**

Display name for the step in the pipeline.

**Command**

The `kubectl rollout` subcommand to run. One of: `restart`, `resume`, `status`, `undo`, `pause`, `history`.

**Kubeconfig Path**

Path to the kubeconfig file, derived from the infrastructure configuration. Default: `${{infra.kube_config_path}}`.

**Resources**

Comma-separated list of workloads to target, in `namespace/Kind/name` format. For example, `default/Deployment/my-app`.

Conditional\*

**Manifest Paths**

Comma-separated list of rendered manifest file paths. Harness parses the files and runs the rollout command on each workload defined in them.

**Release Name**

The Harness release name. Harness resolves the workloads associated with this release and runs the rollout command against them.

**Namespace**

Cluster namespace. Default: `default`.

Optional

**Command Flags**

Additional flags passed to the `kubectl rollout` command. Use JSON format: `[{"Rollout": "--watch=false"}]`.

**Timeout**

Maximum time the step can run before it is marked as failed. Default: `5m`.

\*At least one of **Resources**, **Manifest Paths**, or **Release Name** must be provided.
* * *

#### Choose a rollout commandDirect link to heading(choose-a-rollout-command)

What it does

`restart`

Triggers a rolling restart of all pods in the workload. Use this to force pods to reload a ConfigMap or Secret without changing the deployment spec.

`resume`

Resumes a rollout that was previously paused with `pause`.

`status`

Waits for the rollout to complete and returns success or failure based on whether all pods became ready. The step fails if the rollout does not complete within the timeout.

`undo`

Rolls back the workload to the previous revision.

`pause`

Pauses an in-progress rollout. No further pods are replaced until the rollout is resumed.

`history`

Prints the rollout history for the workload to the step log.
* * *

### Advanced settingsDirect link to heading(advanced-settings)

The following advanced settings are available on the Kubernetes Rollout step.
- **Timeout duration**: Maximum time the step is allowed to run before being terminated.
- **On failure**: Define what happens if the step fails, such as retry, mark as success, or abort.
- **Strategy**: Configure a looping strategy to run this step over a list of values.
- **Conditional execution**: Run this step only when a specified condition is true.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Kubernetes Apply](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply.md) to apply manifests before running a rollout command.
- Go to [Kubernetes Steady State Check](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-steady-state-check.md) to verify workload health after a restart.
- Go to [Failure strategies](../../../../../continuous-delivery.md) to configure what happens when the Rollout step fails.

| [Previous Kubernetes Dry Run](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-dry-run.md) | [Next Kubernetes Canary Delete](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-canary-delete.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Kubernetes Rollout step runs a `kubectl rollout` subcommand against one or more workloads. Use it to restart pods to pick up a new ConfigMap or Secret, pause or resume an in-progress rollout, check rollout status, or undo the last rollout on a workload.

**Step Template ID:** `k8sRolloutStep`

**Step YAML**

```
- name: Kubernetes Rollout
 id: k8sRolloutStep
 deploy:
  uses: k8sRolloutStep
  with:
   command: restart
   resources:
    - default/Deployment/my-app
```
To run a rollout restart on all workloads in a release:

```
- name: Kubernetes Rollout
 id: k8sRolloutStep
 deploy:
  uses: k8sRolloutStep
  with:
   command: restart
   release_name: '<+infra.releaseName>'
```