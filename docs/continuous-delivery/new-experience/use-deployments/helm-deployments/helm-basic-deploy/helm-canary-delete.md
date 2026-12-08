---
title: "helm-canary-delete"
path: /continuous-delivery/new-experience/use-deployments/helm-deployments/helm-basic-deploy/helm-canary-delete.md
depth: 5
in_degree: 3
out_degree: 5
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Before you configure the step, make sure you have the following in place:
- **A Helm service:** Go to [Helm services](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-services.md) to set up your service chart source and values files.
- **A Helm infrastructure:** Go to [Helm infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-infrastructure.md) to connect your cluster and namespace.
- **A Harness delegate in your target cluster:** The delegate runs deployment steps in the cluster.
- **Runtime configuration:** Every Helm stage requires a `runtime` block specifying the connector and namespace. Go to to understand the required fields.
* * *

### Configure the stepDirect link to heading(configure-the-step)

The **Release Name** field is auto-populated from the Canary Deploy step output when you use this step in a canary stage:

You do not need to change this value.

The following parameters are available on the Helm Canary Delete step.

Parameter

Description

Required

**Name**

Display name for this step in the stage canvas. Default: `Helm Canary Delete`.

**Release Name**

The name of the canary Helm release to uninstall. Auto-populated from the Canary Deploy step output. Do not modify this value unless you use a custom canary release name.
* * *

### How the step worksDirect link to heading(how-the-step-works)

The step runs `helm uninstall <canary-release-name> --namespace <namespace>`. All Kubernetes resources tracked in the canary Helm release are removed from the cluster. The stable release and its resources are not affected.
* * *

### Rollback configurationDirect link to heading(rollback-configuration)

In the rollback sequence of a canary stage, the **Release Name** field is pre-wired to the canary release name captured at deploy time:

The step runs conditionally only when `${{rollback.data.PLUGIN_CANARY_RELEASE_NAME != ''}}`, so it is skipped automatically if the stage failed before the canary release was created.
* * *

### Advanced settingsDirect link to heading(advanced-settings)
- **Timeout duration:** Maximum time the step is allowed to run before being terminated.
- **On failure:** Define what happens if the step fails, such as retry, mark as success, or abort.
- **Strategy:** Configure a looping strategy to run this step over a list of values.
- **Conditional execution:** Run this step only when a specified condition is true.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Helm canary deployment](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/basic/canary.md) to understand the full canary deployment flow.
- Go to [Helm Canary Deploy](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-basic-deploy/helm-canary-deploy.md) to review the deploy step reference.

| [Previous Helm Canary Deploy](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-basic-deploy/helm-canary-deploy.md) | [Next Helm Blue Green Deploy](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-basic-deploy/helm-blue-green-deploy.md) |

Last updated 2 months ago

Was this helpful?
```
<+stage.steps.helmCanaryDeployStep.output.outputVariables.canaryRelease>
```
```
${{rollback.data.PLUGIN_CANARY_RELEASE_NAME}}
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Helm Canary Delete step runs `helm uninstall` on the canary release to remove all canary workloads from the cluster. It runs after validation in the main flow and as the first rollback step if the canary stage fails. The stable release is not affected.

**Step Template ID:** `helmCanaryDeleteStep`

**Step YAML**

In the deployment steps \(release name from the Helm Canary Deploy output\):

```
- name: Helm Canary Delete
 id: helmCanaryDeleteStep
 deploy:
  uses: helmCanaryDeleteStep
  with:
   release: <+stage.steps.helmDeployCanaryStep.output.outputVariables.canaryRelease>
```
In the rollback group \(release name from the rollback data, skipped if no canary was created\):

```
- if: ${{rollback.data.PLUGIN_CANARY_RELEASE_NAME != ''}}
 name: Helm Canary Delete Rollback
 id: helmCanaryDeleteStepRollback
 deploy:
  uses: helmCanaryDeleteStep
  with:
   release: ${{rollback.data.PLUGIN_CANARY_RELEASE_NAME}}
```