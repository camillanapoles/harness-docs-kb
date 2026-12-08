---
title: "helm-rollback"
path: /continuous-delivery/new-experience/use-deployments/helm-deployments/helm-basic-deploy/helm-rollback.md
depth: 5
in_degree: 9
out_degree: 7
images_b64: 0
---
### Before you beginDirect link to heading(before-you-begin)

Before you configure the step, make sure you have the following in place:
- **A Helm service:** Go to [Helm services](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-services.md) to set up a service with chart source and values files.
- **A Helm infrastructure:** Go to [Helm infrastructure](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-infrastructure.md) to connect a cluster and namespace.
- **A Harness delegate in target cluster:** The delegate runs deployment steps in the cluster.
- **Runtime configuration:** Every Helm stage requires a `runtime` block specifying connector and namespace. Go to to understand the required fields.
* * *

### Configure the stepDirect link to heading(configure-the-step)

The following parameters are available on the Helm Rollback step.

Parameter

Description

Required

**Name**

Display name for this step in the stage canvas. Default: `Helm Rollback`.

**Skip Steady State Check**

When enabled, skips waiting for workloads to reach ready status after `helm rollback`. Default: `false`.

Optional

**Run Chart Tests**

When enabled, runs `helm test` against the release after a successful rollback. Default: `false`.

**Environment Variables**

Additional environment variables to pass into the Helm plugin execution.

**Command Flags**

Additional flags to append to the `helm rollback` command.
* * *

### How the step worksDirect link to heading(how-the-step-works)

The step reads the Helm release history to determine the rollback target revision, then runs `helm rollback <release-name> <revision>`.

For **basic deployments**, Harness targets the revision immediately before the failed upgrade. For example, if the current release is at revision 3, Harness rolls back to revision 2.

For **canary deployments**, the rollback step receives `PRE_CANARY_RELEASE_REVISION` from the canary deploy step's rollback data. This value takes precedence and causes the rollback to skip the canary revision entirely. For example, if the stable release is at revision 3 after the Helm Basic Deploy step, Harness rolls back to revision 1, not revision 2, which was the canary revision.

Rollback is skipped \(not failed\) when:
- No prior release exists in the cluster
- Only one revision exists with no earlier history to restore
- The target revision itself has a failed status
* * *

### Advanced settingsDirect link to heading(advanced-settings)
- **Timeout duration:** Maximum time the step is allowed to run before being terminated.
- **On failure:** Define what happens if the step fails, such as retry, mark as success, or abort.
- **Strategy:** Configure a looping strategy to run this step over a list of values.
- **Conditional execution:** Run this step only when a specified condition is true.
* * *

### Next stepsDirect link to heading(next-steps)
- Go to [Helm basic deployment](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/basic.md) to understand when rollback runs automatically.
- Go to [Helm canary deployment](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/basic/canary.md) to understand the canary rollback flow.
- Go to [Helm Basic Deploy](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-basic-deploy.md) to review the deploy step reference.

| [Previous Helm Blue Green Swap](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-basic-deploy/helm-blue-green-swap.md) | [Next Helm Delete](../../../../../continuous-delivery/new-experience/use-deployments/helm-deployments/helm-basic-deploy/helm-delete.md) |

Last updated 2 months ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

The Helm Rollback step runs `helm rollback` to revert a Helm release to a previous revision. Harness adds this step automatically to the rollback sequence of every Helm stage and determines the target revision based on the deployment strategy.

**Step Template ID:** `helmRollbackStep`

**Step YAML**

```
- name: Helm Rollback
 id: helmRollbackStep
 deploy:
  uses: helmRollbackStep
```