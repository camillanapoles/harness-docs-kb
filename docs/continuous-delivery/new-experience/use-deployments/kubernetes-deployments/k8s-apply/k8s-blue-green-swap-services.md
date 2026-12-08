---
title: "k8s-blue-green-swap-services"
path: /continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-blue-green-swap-services.md
depth: 5
in_degree: 5
out_degree: 6
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Before you configure the step, make sure you have the following in place:
- **A Kubernetes service:** Go to [Kubernetes services](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/kubernetes-services.md) to set up service manifests and artifact source.
- **A Kubernetes infrastructure:** Go to [Kubernetes infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/kubernetes-infrastructure.md) to connect your cluster and namespace.
- **A Harness delegate in target cluster:** The delegate runs deployment steps in the cluster.
- **Runtime configuration:** Every Kubernetes stage requires a `runtime` block specifying the connector and namespace. Go to to understand the required fields.
* * *

### Configure the stepDirect link to heading(configure-the-step)

The **Stable Service** and **Stage Service** fields are auto-populated from the Blue Green Deploy step output when you use this step in a blue-green stage:

You do not need to change these values.

The following parameters are available on the step.

Parameter

Description

Required

**Name**

Display name for this step in the stage canvas. Default: `Kubernetes Blue Green Swap Services Selectors`.

**Stable Service**

The name of the service currently receiving production traffic. Auto-populated from the Blue Green Deploy step output.

**Stage Service**

The name of the service currently receiving stage traffic. Auto-populated from the Blue Green Deploy step output.

**Kubeconfig Path**

Path to the kubeconfig file. Default: `${{infra.kube_config_path}}`.

Optional

**Namespace**

Target namespace where both services run. Default: `${{infra.namespace}}`.

**Release Name**

Name used to track Harness release history. Default: `${{infra.releaseName}}`.

**Working Directory**

Optional working directory for the swap operation.

**Log Level**

Verbosity of step logs. Default: `info`.
* * *

### How the step worksDirect link to heading(how-the-step-works)

The step updates the selector on each service to point to the new pod color:
- The primary service selector changes from the old color to the new color, routing production traffic to the new pod set.
- The stage service selector changes from the new color to the old color, routing stage traffic to the old pod set.

The color labels \(`harness.io/color: blue` or `harness.io/color: green`\) on the pod sets do not change; only the service selectors are updated. Both pod sets continue running after the swap.
* * *

### RollbackDirect link to heading(rollback)

In the rollback group, the step is pre-wired to the service names captured by the Blue Green Deploy step:

If the failure occurred before the swap, the rollback swap is a no-op and the old version continues serving traffic. If the swap had already occurred, the rollback re-swaps selectors to restore the previous version as primary. The pod sets are not deleted; only the service selectors change.
* * *

### Advanced settingsDirect link to heading(advanced-settings)
- **Timeout duration:** Maximum time the step is allowed to run before being terminated.
- **On failure:** Define what happens if the step fails, such as retry, mark as success, or abort.
- **Strategy:** Configure a looping strategy to run this step over a list of values.
- **Conditional execution:** Run this step only when a specified condition is true.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Kubernetes blue-green deployment](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/rolling/blue-green.md) to understand the full blue-green deployment flow.
- Go to [Kubernetes Blue Green Stage Scale Down](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-blue-green-stage-scale-down.md) to clean up the old pod set after a successful swap.

| [Previous Kubernetes Canary Deploy](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-canary-deploy.md) | [Next Kubernetes Rolling Deploy](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-rolling-deploy.md) |

Last updated 2 months ago

Was this helpful?
```
${{stage.steps.k8sBlueGreenDeployStep.output.outputVariables.stableService}}
${{stage.steps.k8sBlueGreenDeployStep.output.outputVariables.stageService}}
```
```
${{rollback.data.PLUGIN_STABLE_SERVICE}}
${{rollback.data.PLUGIN_STAGE_SERVICE}}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Kubernetes Blue Green Swap Services Selectors step updates service selectors to route production traffic to the new pod set and stage traffic to the old pod set. Run this step after validating the new version through the stage service.

**Step Template ID:** `k8sBlueGreenSwapServicesSelectorsStep`

**Step YAML**

In the deployment steps \(service names from the Blue Green Deploy step output\):

```
- name: Kubernetes Blue Green Swap Services Selectors
 id: k8sBlueGreenSwapServicesSelectorsStep
 deploy:
  uses: k8sBlueGreenSwapServicesSelectorsStep
  with:
   stable_service: ${{stage.steps.k8sBlueGreenDeployStep.output.outputVariables.stableService}}
   stage_service: ${{stage.steps.k8sBlueGreenDeployStep.output.outputVariables.stageService}}
   is_openshift: ${{stage.steps.k8sBlueGreenDeployStep.output.outputVariables.isOpenshift}}
```
In the rollback group \(service names from the rollback data\):

```
- name: Kubernetes Blue Green Rollback Swap Services Selectors
 id: k8sBlueGreenRollbackSwapServicesSelectorsStep
 deploy:
  uses: k8sBlueGreenSwapServicesSelectorsStep
  with:
   stable_service: ${{rollback.data.PLUGIN_STABLE_SERVICE}}
   stage_service: ${{rollback.data.PLUGIN_STAGE_SERVICE}}
   is_openshift: ${{rollback.data.HARNESS_IS_OPENSHIFT}}
```