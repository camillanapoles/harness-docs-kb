---
title: "k8s-blue-green-stage-scale-down"
path: /continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-blue-green-stage-scale-down.md
depth: 5
in_degree: 4
out_degree: 6
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Before you configure the step, make sure you have the following in place:
- **A Kubernetes service:** Go to [Kubernetes services](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/kubernetes-services.md) to set up service manifests and artifact source.
- **A Kubernetes infrastructure:** Go to [Kubernetes infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/kubernetes-infrastructure.md) to connect a cluster and namespace.
- **A Harness delegate in target cluster:** The delegate runs deployment steps in the cluster.
- **Runtime configuration:** Every Kubernetes stage requires a `runtime` block specifying connector and namespace. Go to to understand the required fields.
* * *

### Configure the stepDirect link to heading(configure-the-step)

The following parameters are available on the Kubernetes Blue Green Stage Scale Down step.

Parameter

Description

Required

**Name**

Display name for this step in the stage canvas. Default: `Kubernetes Blue Green Stage Scale Down`.

**Kubeconfig Path**

Path to the kubeconfig file. Default: `${{infra.kube_config_path}}`.

Optional

**Namespace**

Target namespace. Default: `${{infra.namespace}}`.

**Release Name**

Name used to look up the release history for the old pod set. Default: `${{infra.releaseName}}`.

**Log Level**

Verbosity of step logs. Default: `info`.

**RELEASE NAME MUST BE UNIQUE PER NAMESPACE**

When deploying multiple services to the same namespace using blue-green, each service must have a unique release name. If multiple services share the same release name, the Scale Down step may incorrectly identify which deployment to scale down.
* * *

### How the step worksDirect link to heading(how-the-step-works)

The step removes the following resources for the old \(inactive\) pod set:
- HorizontalPodAutoscaler and PodDisruptionBudget resources
- Deployments, DeploymentConfigs, and StatefulSets
- DaemonSets \(scaled to zero replicas\)

**RESOURCES ARE DELETED, NOT SCALED TO ZERO**

The Scale Down step deletes workload resources rather than setting replicas to zero. This prevents HPA from overriding a zero-replica state on subsequent deployments. HPA and PDB resources deleted during Scale Down are not recreated during rollback; they require redeployment to restore.
* * *

### Advanced settingsDirect link to heading(advanced-settings)
- **Timeout duration:** Maximum time the step can run before Harness terminates it.
- **On failure:** Define what happens if the step fails, such as retry, mark as success, or abort.
- **Strategy:** Configure a looping strategy to run this step over a list of values.
- **Conditional execution:** Run this step only when a specified condition is true.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Kubernetes blue-green deployment](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/rolling/blue-green.md) to understand when to use this step in the blue-green flow.
- Go to [Kubernetes Blue Green Swap Services Selectors](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-blue-green-swap-services.md) to configure the step that routes production traffic before scale-down.

| [Previous Kubernetes Canary Delete](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-canary-delete.md) | [Next Helm](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Kubernetes Blue Green Stage Scale Down step removes the old pod set after a successful blue-green swap. Add it after the Swap Services Selectors step when you want to free cluster resources once you are confident the new version is stable.

**Step Template ID:** `k8sBlueGreenStageScaleDownStep`

**Step YAML**

```
- name: Kubernetes Blue Green Stage Scale Down
 id: k8sBlueGreenStageScaleDownStep
 deploy:
  uses: k8sBlueGreenStageScaleDownStep
  with:
   pruning: false
```