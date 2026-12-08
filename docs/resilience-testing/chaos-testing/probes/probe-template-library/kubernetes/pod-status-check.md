---
title: "pod-status-check"
path: /resilience-testing/chaos-testing/probes/probe-template-library/kubernetes/pod-status-check.md
depth: 5
in_degree: 7
out_degree: 4
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Use this probe template to:
- Verify that pods stay in the `Running` state during chaos experiments.
- Validate pod health after failures and restarts.
- Monitor application availability continuously.
- Confirm that pods recover to a healthy state after disruptions.
* * *

## How the probe worksDirect link to heading(how-the-probe-works)

The template configures a Command Probe that runs `healthchecks -name pod-level`. The utility resolves the target pods from `TARGET_LABELS`, `TARGET_NAMES`, `TARGET_KIND`, and `TARGET_NAMESPACE`, queries the Kubernetes API, and prints `[Pass]` when every resolved pod is in a healthy `Running` state. The comparator passes the probe when the output contains `[Pass]`, and fails it otherwise.
* * *

## PrerequisitesDirect link to heading(prerequisites)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure installed in the target cluster.
- **Namespace access:** Access to the target namespace and pods.
- **RBAC permissions:** Permissions for the chaos service account to query pod status.
* * *

## Probe propertiesDirect link to heading(probe-properties)

### CommandDirect link to heading(command)

### ComparatorDirect link to heading(comparator)

Type

Criteria

Value

string

contains

`[Pass]`

The probe passes when the command output contains `[Pass]`, which indicates that every targeted pod is in a healthy `Running` state.

### Environment variablesDirect link to heading(environment-variables)

Variable

Description

Required

Default

`TARGET_LABELS`

Comma-separated list of labels used to filter pods \(for example, `app=nginx,tier=frontend`\).

No
`TARGET_NAMES`

Comma-separated list of target pod names.
`TARGET_NAMESPACE`

Namespace of the target pods.

Yes
`TARGET_KIND`

Kind of the owning workload \(for example, `deployment`, `statefulset`, `daemonset`\).

`deployment`

`STATUS_CHECK_TIMEOUT`

Maximum time in seconds to wait for the status check.

`180`

`STATUS_CHECK_DELAY`

Delay in seconds between status checks.

`2`
* * *

## Run propertiesDirect link to heading(run-properties)

Property

`timeout`

Maximum time to wait for the probe to complete \(for example, `30s`, `1m`, `5m`\).

`180s`

`interval`

Time between probe executions \(for example, `1s`, `5s`, `10s`\).

`1s`

`attempt`

Number of retry attempts before the probe is marked as failed.

Integer

`1`

`pollingInterval`

Time between retry attempts \(for example, `1s`, `5s`, `10s`\).
`initialDelay`

Initial delay before the probe starts \(for example, `0s`, `10s`, `30s`\).
`stopOnFailure`

Stop the experiment if the probe fails.

Boolean

`false`

`verbosity`

Log verbosity level \(`info`, `debug`, `trace`\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Pod Status Check probe fails because no pods matched the target

The selectors did not resolve any pods. Confirm that TARGET\_LABELS, TARGET\_NAMES, and TARGET\_NAMESPACE match running pods, and that TARGET\_KIND matches the owning workload. An empty match is treated as a failure.

Pod Status Check probe fails with a forbidden or RBAC error

The chaos service account does not have permission to read pods in the target namespace. Grant get and list on pods for the chaos service account in that namespace, then rerun the experiment.

Pod Status Check probe times out before pods reach Running

The pods did not reach a healthy Running state within STATUS\_CHECK\_TIMEOUT. Increase STATUS\_CHECK\_TIMEOUT and the run-property timeout, and inspect the pods with kubectl describe pod to find pending, crash-loop, or image-pull issues.
* * *

## Related probe templatesDirect link to heading(related-probe-templates)

The following probe templates validate related resources:
- [Container Restart Check](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/kubernetes/container-restart-check.md): Validate that container restart counts stay within a threshold.
- [Pod Replica Count Check](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/kubernetes/pod-replica-count-check.md): Validate that a workload keeps its minimum healthy replicas.
- [Built-in probe templates](../../../../../resilience-testing/chaos-testing/probes/probe-templates.md): Browse the full probe template library.

Last updated 1 month ago

Was this helpful?
```bash
healthchecks -name pod-level
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Pod Status Check is a built-in Command Probe template that validates the current state of Kubernetes pods during a chaos experiment. It confirms that the targeted pods reach the expected `Running` state, which makes it one of the most fundamental checks for application availability. You select pods by label, by name, or by the owning workload kind and namespace.

The probe runs the `healthchecks` utility bundled in the chaos probe image, queries the Kubernetes API, and prints `[Pass]` when every targeted pod is healthy. The comparator marks the probe as passed when the output contains `[Pass]`.

**BUILT-IN PROBE TEMPLATE**

This is a built-in Command Probe template that runs on Kubernetes chaos infrastructure. Add it to an experiment from the probe library and customize its inputs. Go to [Built-in probe templates](../../../../../resilience-testing/chaos-testing/probes/probe-templates.md) to browse the full library, or go to [Command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) to understand how command probes work.