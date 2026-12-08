---
title: "cf-app-jvm-memory-stress"
path: /resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-memory-stress.md
depth: 4
in_degree: 3
out_degree: 8
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Heap saturation:** Test the app's reaction to a near-full heap \(latency spikes, GC pressure, OOM events\).
- **Non-heap saturation:** Surface class-loading bugs or runaway metaspace consumption.
- **Autoscaler validation:** Confirm memory-based scaling rules trigger correctly.
- **GC tuning:** Identify GC settings that cause excessive pause times under pressure.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Linux chaos infrastructure installed in one of the , with network access to the Cloud Foundry API and UAA endpoints.
- **CF and BOSH credentials:** The `CF_*`, `UAA_SERVER_ENDPOINT`, and `BOSH_*` credentials are configured on the chaos infrastructure host. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to set them.
- **Target identifiers:** You know the `organization`, `space`, `app`, and the `boshDeployment` that manages the cluster.
- **Java app:** The target app is a Java workload exposing a JVM debug agent on `port` \(default `9091`\).
- `javaHome`**:** Either `JAVA_HOME` is set on the container, or you provide `javaHome` explicitly.

### PermissionsDirect link to heading(permissions)

Action

Requirement

List apps the CF user can access

`SpaceDeveloper`, `SpaceAuditor`, `OrgManager`, or `OrgAuditor`; scopes `cloud_controller.read` or `cloud_controller.admin`

List BOSH deployments

BOSH user with `bosh.read` scope

SSH to a Diego cell via BOSH

BOSH UAA token with `bosh.ssh` or `bosh.admin` scope

Attach the JVM agent to the target container

Operator with `sudo` or root on the cell host

Go to [Cloud Foundry fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/permissions.md) for the combined permissions that cover every Cloud Foundry fault.

### AuthenticationDirect link to heading(authentication)

The fault signs in to the Cloud Foundry API with `CF_USERNAME` and `CF_PASSWORD`, and to the BOSH director with `BOSH_CLIENT` and `BOSH_CLIENT_SECRET`. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to configure them on the chaos infrastructure host.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add CF app JVM memory stress to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`deploymentModel`

Linux chaos infrastructure placement model. One of `model-1` or `model-2`.

`organization`

CF organization that owns the app.

`space`

CF space within the organization.

`app`

Java app to stress.

**Chaos**

`duration`

Total chaos duration.

`30s`

`memoryType`

Memory region to fill. One of `heap` or `non-heap`.

`heap`

`rampTime`

Wait period in seconds before and after the fault.

`0`

**Targeting**

`instanceAffectedPercentage`

Percentage of instances to target. `0` targets exactly one.

**Advanced**

`port`

JVM agent port inside the container.

`9091`

`javaHome`

Value of `JAVA_HOME`. Not required if the Java binary is on the container's `PATH`.

`""`

`boshDeployment`

BOSH deployment name. Required for `deploymentModel: model-2`.

`""`

`faultInjectorLocation`

`local` or `vSphere`. Required for `deploymentModel: model-2`.

`local`

`faultInjectorPort`

Local port used by the fault-injector.

`50320`

`skipSSLValidation`

Skip SSL validation when calling CF APIs.

`false`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

### Pressure on non-heapDirect link to heading(pressure-on-non-heap)

This example fills the non-heap memory of the `cf-app` JVM for 60 seconds.

### Stress multiple instancesDirect link to heading(stress-multiple-instances)

This example fills the heap of 50% of the `cf-app` instances for 30 seconds.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault authenticates to Cloud Foundry and BOSH, locates the target app instance\(s\), attaches an agent to the JVM via the debug port, and allocates memory in the region selected by `memoryType` until the configured pressure is reached. The pressure is held for `duration` seconds and released on completion.
- JVM heap \(or non-heap\) utilization climbs toward its limit.
- Garbage collection runs more frequently and pause times typically rise.
- The app may experience `OutOfMemoryError` if the configured workload exceeds the limit; the platform may restart the instance.
- After the fault ends, memory utilization returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **GC behavior:** Inspect JVM GC metrics \(pause time, frequency\).
- **Latency:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert P95 latency stays within SLO.
- **Instance health:** Watch `cf app <name>` for `CRASHED` instances during heavy heap pressure.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- The JVM agent is detached when `duration` elapses, releasing memory.
- If the JVM crashed with `OutOfMemoryError`, Cloud Foundry restarts the instance automatically.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **JVM process only:** Targets the JVM process inside the container, not the host.
- **Debug port required:** Requires the JVM debug port \(`port`\) to be reachable inside the container.
- **High non-heap limits:** `non-heap` pressure may not always trigger expected behavior if your JVM has high non-heap limits.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

CF app JVM memory stress fails with 'JAVA\_HOME not found'

Set the `javaHome` tunable to the absolute path of the JDK on the container \(for example, `/usr/lib/jvm/openjdk`\). Confirm with `cf ssh <app> -c 'echo $JAVA_HOME'`.

App keeps crashing during heap stress

If the app crashes repeatedly with `OutOfMemoryError`, the configured pressure exceeds the heap limit. Reduce `duration`, decrease the targeted region's size, or increase the app's memory quota with `cf scale <app> -m <memory>`.

Memory does not return to baseline after the experiment

Trigger a full GC with the CF app JVM trigger GC fault, or restage the app: `cf restage <app>`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [CF app JVM CPU stress](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-cpu-stress.md): Apply CPU pressure instead of memory pressure.
- [CF app JVM trigger GC](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-trigger-gc.md): Force a GC cycle to test pause-time behavior.

| [Previous CF App JVM CPU Stress](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-cpu-stress.md) | [Next CF App JVM Method Exception](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-method-exception.md) |

Last updated 12 days ago

Was this helpful?
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-jvm-memory-stress
 labels:
  name: app-jvm-memory-stress
spec:
 cfAppJVMChaos/inputs:
  duration: 60s
  deploymentModel: model-2
  faultInjectorLocation: vSphere
  app: cf-app
  organization: dev-org
  space: dev-space
  boshDeployment: cf
  memoryType: non-heap
```
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-jvm-memory-stress
 labels:
  name: app-jvm-memory-stress
spec:
 cfAppJVMChaos/inputs:
  duration: 30s
  deploymentModel: model-2
  faultInjectorLocation: vSphere
  app: cf-app
  organization: dev-org
  space: dev-space
  boshDeployment: cf
  memoryType: heap
  instanceAffectedPercentage: 50
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CF app JVM memory stress drives sustained memory pressure inside the JVM of one or more instances of a Java-based `app`. You choose whether the pressure targets the heap or non-heap \(metaspace, code cache\) via the `memoryType` tunable. The fault runs for `duration` seconds and then releases the pressure.

Use CF app JVM memory stress to validate the application's behavior near the memory limit: garbage-collection pause times, `OutOfMemoryError` handling, autoscaling decisions, and downstream consumer experience while the JVM is constrained.

Property

Value

**Fault ID**

`cf-app-jvm-memory-stress`

**Target**

Java app instances on Cloud Foundry

**Failure type**

Resource

**Chaos infrastructure**

Linux

**Supported environments**

Java apps in all . Non-Java apps are not supported.

**Reversible**

Yes. The fault detaches its JVM agent and releases the memory when it ends.