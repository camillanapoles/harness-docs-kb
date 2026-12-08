---
title: "container-restart-check"
path: /resilience-testing/chaos-testing/probes/probe-template-library/kubernetes/container-restart-check.md
depth: 5
in_degree: 4
out_degree: 4
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Use this probe template to:
- Verify that containers do not restart excessively during chaos experiments.
- Monitor container stability during resource stress.
- Validate application resilience to failures.
- Confirm that pods maintain healthy restart counts.
* * *

## How the probe worksDirect link to heading(how-the-probe-works)

The template configures a Command Probe that runs `healthchecks -name validate-container-restart`. The utility resolves the target pods from `TARGET_LABELS`, `TARGET_NAMES`, `TARGET_KIND`, and `TARGET_NAMESPACE`, reads the restart count of the container named in `TARGET_CONTAINER`, and prints `[Pass]` when the count is at or below `CONTAINER_RESTART`. The comparator passes the probe when the output contains `[Pass]`, and fails it otherwise.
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

The probe passes when the command output contains `[Pass]`, which indicates that container restart counts are at or below the acceptable threshold.

### Environment variablesDirect link to heading(environment-variables)

Variable

Description

Required

Default

`TARGET_LABELS`

Comma-separated list of labels used to filter pods \(for example, `app=nginx,env=prod`\).

No
`TARGET_NAMES`

Comma-separated list of target pod names.
`TARGET_NAMESPACE`

Namespace of the target pods.

Yes
`TARGET_KIND`

Kind of the owning workload \(for example, `deployment`, `statefulset`, `daemonset`\).

`deployment`

`TARGET_CONTAINER`

Name of the container to check the restart count for.
`CONTAINER_RESTART`

Maximum allowed restart count. The restart count must be equal to or less than this value.

`1`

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

Container Restart Check probe fails because the container exceeded the restart threshold

The container restart count is higher than CONTAINER\_RESTART, which usually means the workload is crash-looping under the injected fault. Inspect the pod with kubectl describe pod and check container logs with kubectl logs --previous to find the crash cause, then either fix the workload or raise CONTAINER\_RESTART if a higher count is acceptable.

Container Restart Check probe fails because no pods or containers matched

The selectors did not resolve any pods, or TARGET\_CONTAINER did not match a container in the resolved pods. Confirm that TARGET\_LABELS, TARGET\_NAMES, TARGET\_NAMESPACE, and TARGET\_KIND identify the workload, and that TARGET\_CONTAINER matches a container name in the pod spec.

Container Restart Check probe fails with a forbidden or RBAC error

The chaos service account does not have permission to read pods in the target namespace. Grant get and list on pods for the chaos service account in that namespace, then rerun the experiment.
* * *

## Related probe templatesDirect link to heading(related-probe-templates)

The following probe templates validate related resources:
- [Pod Status Check](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/kubernetes/pod-status-check.md): Validate that pods stay in the Running state.
- [Pod Warnings Check](../../../../../resilience-testing/chaos-testing/probes/probe-template-library/kubernetes/pod-warnings-check.md): Detect warning events in pod events.
- [Built-in probe templates](../../../../../resilience-testing/chaos-testing/probes/probe-templates.md): Browse the full probe template library.

Last updated 1 month ago

Was this helpful?
```bash
healthchecks -name validate-container-restart
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Container Restart Check is a built-in Command Probe template that validates whether the restart count of a container stays within an acceptable threshold during a chaos experiment. Use it to confirm that a workload does not enter a restart or crash loop while a fault stresses the application. You select pods by label, by name, or by the owning workload kind and namespace.

The probe runs the `healthchecks` utility bundled in the chaos probe image, queries the Kubernetes API, and prints `[Pass]` when the restart count of the targeted container is at or below `CONTAINER_RESTART`. The comparator marks the probe as passed when the output contains `[Pass]`.

**BUILT-IN PROBE TEMPLATE**

This is a built-in Command Probe template that runs on Kubernetes chaos infrastructure. Add it to an experiment from the probe library and customize its inputs. Go to [Built-in probe templates](../../../../../resilience-testing/chaos-testing/probes/probe-templates.md) to browse the full library, or go to [Command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) to understand how command probes work.