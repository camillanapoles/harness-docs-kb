---
title: "k8s-canary-delete"
path: /continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-canary-delete.md
depth: 5
in_degree: 4
out_degree: 6
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Before you configure the step, make sure you have the following in place:
- **A Kubernetes service:** Go to [Kubernetes services](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/kubernetes-services.md) to set up service manifests and artifact source.
- **A Kubernetes infrastructure:** Go to [Kubernetes infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/kubernetes-infrastructure.md) to connect your cluster and namespace.
- **A Harness delegate in target cluster:** The delegate runs deployment steps in your cluster.
- **Runtime configuration:** Every Kubernetes stage requires a `runtime` block specifying connector and namespace. Go to to understand the required fields.
* * *

### Configure the stepDirect link to heading(configure-the-step)

The following parameters are available on the Kubernetes Canary Delete step.

Parameter

Description

Required

**Name**

Display name for this step. Default: `Kubernetes Canary Delete`.

**Resource Name**

Reference to the canary workload to delete. Auto-populated from the Canary Deploy step output: `<+stage.steps.k8sCanaryDeployStep.output.outputVariables.canaryWorkloads>`.

**Kubeconfig Path**

Path to the kubeconfig file. Default: `${{infra.kube_config_path}}`.

Optional

**Namespace**

Kubernetes namespace where the canary workload runs. Default: `${{infra.namespace}}`.

**Log Level**

Verbosity of step logs. Default: `info`.

**OpenShift Mode**

Enable when deploying to an OpenShift cluster. Auto-populated from the Canary Deploy step output.

**Command Flags**

Additional flags passed to the underlying `kubectl delete` command. Use JSON format: `[{"Delete": "--force --grace-period=0"}]`.

The **Resource Name** field is auto-populated when you use this step after a Canary Deploy step. You do not need to change it.
* * *

### How the step worksDirect link to heading(how-the-step-works)

The step retrieves the canary workload name from the **Resource Name** input and runs `kubectl delete` targeting the canary Deployment. All canary-suffixed resources tracked in the release history are deleted, including:
- The canary Deployment
- The cloned canary Service
- Any canary-suffixed ConfigMaps, Secrets, HorizontalPodAutoscalers, and PodDisruptionBudgets

The stable workload and stable service are not affected.
* * *

### Rollback configurationDirect link to heading(rollback-configuration)

In the rollback section of a canary stage, the **Resource Name** field is pre-wired to the canary workload list captured at deploy time:

The **OpenShift Mode** field is similarly pre-wired:

These ensure rollback always targets the exact canary resources that were created, even if the deployment partially succeeded.
* * *

### Advanced settingsDirect link to heading(advanced-settings)
- **Timeout duration:** Maximum time the step is allowed to run before being terminated.
- **On failure:** Define what happens if the step fails, such as retry, mark as success, or abort.
- **Strategy:** Configure a looping strategy to run this step over a list of values.
- **Conditional execution:** Run this step only when a specified condition is true.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Kubernetes canary deployment](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/rolling/canary.md) to understand the full canary deployment flow.
- Go to [Kubernetes Canary Deploy](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-canary-deploy.md) to review the deploy step reference.

| [Previous Kubernetes Rollout](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-rollout.md) | [Next Kubernetes Blue Green Stage Scale Down](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-blue-green-stage-scale-down.md) |

Last updated 2 months ago

Was this helpful?
```
${{rollback.data.PLUGIN_CANARY_WORKLOADS}}
```
```
${{rollback.data.HARNESS_IS_OPENSHIFT}}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Kubernetes Canary Delete step removes the canary workload and all canary-suffixed resources created by the Canary Deploy step. It runs after validation in the main flow and as the first rollback step if the canary stage fails.

**Step Template ID:** `k8sCanaryDeleteStep`

**Step YAML**

In the deployment steps \(resource names from the Canary Deploy step output\):

```
- name: Kubernetes Canary Delete
 id: k8sCanaryDeleteStep
 deploy:
  uses: k8sCanaryDeleteStep
  with:
   resources: <+stage.steps.k8sCanaryDeployStep.output.outputVariables.canaryWorkloads>
   is_openshift: <+stage.steps.k8sCanaryDeployStep.output.outputVariables.isOpenshift>
```
In the rollback group \(resource names from the rollback data\):

```
- name: Kubernetes Canary Rollback Delete
 id: k8sCanaryRollbackDeleteStep
 deploy:
  uses: k8sCanaryDeleteStep
  with:
   select_delete_resources: resources
   resources: ${{rollback.data.PLUGIN_CANARY_WORKLOADS}}
   is_openshift: ${{rollback.data.HARNESS_IS_OPENSHIFT}}
```