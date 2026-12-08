---
title: "helm-delete"
path: /continuous-delivery/new-experience/use-deployments/helm-deployments/helm-basic-deploy/helm-delete.md
depth: 5
in_degree: 4
out_degree: 5
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Before you configure the step, make sure you have the following in place:
- **A Helm service:** Go to [Helm services](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-services.md) to set up a service with a chart source and values files.
- **A Helm infrastructure:** Go to [Helm infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-infrastructure.md) to connect a cluster and namespace.
- **A Harness delegate in the target cluster:** The delegate runs deployment steps in the cluster.
- **Runtime configuration:** Every Helm stage requires a `runtime` block specifying a connector and namespace. Go to to understand the required fields.
* * *

### Configure the stepDirect link to heading(configure-the-step)

The following parameters are available on the Helm Delete step.

Parameter

Description

Required

**Name**

Display name for this step in the stage canvas. Default: `Helm Delete`.

**Release Name**

The name of the Helm release to uninstall. When left empty, Harness uses the release name derived from the infrastructure definition.

Optional

**Dry Run**

When enabled, runs the uninstall in dry-run mode without making any changes to the cluster. Use this to preview which resources would be removed. Default: `false`.

**Environment Variables**

Additional environment variables to pass into the Helm plugin execution.

**Command Flags**

Additional flags to append to the `helm uninstall` command.
* * *

### How the step worksDirect link to heading(how-the-step-works)

The step runs `helm uninstall <release-name> --namespace <namespace>` and removes all Kubernetes resources tracked in that Helm release from the cluster. Helm also removes the release history entry from the namespace.

If **Dry Run** is enabled, Harness runs `helm uninstall --dry-run` and prints the resources that would be deleted without making any changes to the cluster.
* * *

### Advanced settingsDirect link to heading(advanced-settings)
- **Timeout duration:** Maximum time the step can run before Harness terminates it.
- **On failure:** Define what happens if the step fails, such as retry, mark as success, or abort.
- **Strategy:** Configure a looping strategy to run this step over a list of values.
- **Conditional execution:** Run this step only when a specified condition is true.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Helm Basic Deploy](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-basic-deploy.md) to review the deploy step reference.
- Go to [Helm Rollback](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-basic-deploy/helm-rollback.md) to review the rollback step reference.

| [Previous Helm Rollback](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-basic-deploy/helm-rollback.md) | [Next Serverless](../../../../../continuous-delivery/new-experience/use-deployments/serverless-deployments.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Helm Delete step runs `helm uninstall` to remove a Helm release and all its associated Kubernetes resources from the cluster. Use it to clean up a release after deployment, tear down a test environment, or as a standalone cleanup step in a pipeline.

**Step Template ID:** `helmDeleteStep`

**Step YAML**

```
- name: Helm Delete
 id: helmDeleteStep
 deploy:
  uses: helmDeleteStep
  with:
   release: my-release
```