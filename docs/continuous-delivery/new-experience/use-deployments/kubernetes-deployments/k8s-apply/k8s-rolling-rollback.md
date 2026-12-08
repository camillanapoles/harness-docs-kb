---
title: "k8s-rolling-rollback"
path: /continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-rolling-rollback.md
depth: 5
in_degree: 5
out_degree: 6
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Before you configure the step, make sure you have the following in place:
- **A Kubernetes service:** Go [Kubernetes services](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/kubernetes-services.md) to set up service manifests and artifact source.
- **A Kubernetes infrastructure:** Go [Kubernetes infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/kubernetes-infrastructure.md) to connect your cluster and namespace.
- **A Harness delegate in your target cluster:** The delegate runs deployment steps in your cluster.
- **Runtime configuration:** Every Kubernetes stage requires a `runtime` block specifying connector and namespace. Go to understand required fields.
* * *

### Configure the stepDirect link to heading(configure-the-step)

The following parameters are available on the Kubernetes Rolling Rollback step.

Parameter

Description

Required

**Name**

Display name for this step. Default: `Kubernetes Rolling Rollback`.

**Enable Kubernetes Pruning**

When enabled, removes resources from the cluster that are not in the rollback release manifests before re-applying. Default: `false`.

Optional

**Kubeconfig Path**

Path to the kubeconfig file. Default: `${{infra.kube_config_path}}`.

**Namespace**

Target namespace. Default: `${{infra.namespace}}`.

**Release Name**

Release name used to look up the rollback target in the cluster secret. Default: `${{infra.releaseName}}`.
* * *

### How the step worksDirect link to heading(how-the-step-works)

The step retrieves the previous release manifests from the Harness release history secret stored in the target namespace and re-applies them using `kubectl apply`.

With **Enable Kubernetes Pruning** set to `true`, resources that exist in the current release but not in the rollback release are deleted before the rollback manifests are applied. With it set to `false`, only the apply runs and any extra resources remain in the cluster.
* * *

### Advanced settingsDirect link to heading(advanced-settings)
- **Timeout duration:** Maximum time the step is allowed to run before being terminated.
- **On failure:** Define what happens if the step fails, such as retry, mark as success, or abort.
- **Strategy:** Configure a looping strategy to run this step over a list of values.
- **Conditional execution:** Run this step only when a specified condition is true.
* * *

### Next stepsDirect link to heading(next-steps)
- Go [Kubernetes rolling deployment](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/rolling.md) to understand when rollback runs automatically.
- Go [Kubernetes Rolling Deploy](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-rolling-deploy.md) to review the deploy step reference.

| [Previous Kubernetes Steady State Check](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-steady-state-check.md) | [Next Kubernetes Diff](../../../../../continuous-delivery/new-experience/use-deployments/kubernetes-deployments/k8s-apply/k8s-diff.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Kubernetes Rolling Rollback step re-applies the manifests from the last successful release stored in the cluster release history secret. Harness runs this step automatically when a rolling or canary stage fails. You can also add it manually to a rollback group.

**Step Template ID:** `k8sRollingRollbackStep`

**Step YAML**

```
- name: Kubernetes Rolling Rollback
 id: k8sRollingRollbackStep
 deploy:
  uses: k8sRollingRollbackStep
```