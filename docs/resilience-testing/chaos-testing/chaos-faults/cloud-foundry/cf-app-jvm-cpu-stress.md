---
title: "cf-app-jvm-cpu-stress"
path: /resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-cpu-stress.md
depth: 4
in_degree: 3
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Throughput limits:** Measure the application's behavior at the edge of its compute envelope.
- **Autoscaler validation:** Confirm horizontal scaling rules trigger correctly and pull traffic away from the stressed instance.
- **Thread pool tuning:** Check whether thread pools handle requests gracefully under contention.
- **Alert thresholds:** Distinguish transient spikes from sustained pressure that should page on-call.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Linux chaos infrastructure installed in one of the , with network access to the Cloud Foundry API and UAA endpoints.
- **CF and BOSH credentials:** The `CF_*`, `UAA_SERVER_ENDPOINT`, and `BOSH_*` credentials are configured on the chaos infrastructure host. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to set them.
- **Target identifiers:** You know the `organization`, `space`, `app`, and the `boshDeployment` that manages the cluster.
- **Java app:** The target app is a Java workload. The fault relies on the JVM exposing a debug agent on `port` \(default `9091`\).
- `javaHome`**:** Either the `JAVA_HOME` environment variable is set on the container, or you provide `javaHome` explicitly.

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

Configure the following tunables when you add CF app JVM CPU stress to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`deploymentModel`

Linux chaos infrastructure placement model. One of `model-1` or `model-2`. For `model-1`, `boshDeployment` and `faultInjectorLocation` are not required.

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

`cpu`

Number of CPU cores to saturate inside the JVM.

`2`

`rampTime`

Wait period in seconds before and after the fault.

`0`

**Targeting**

`instanceAffectedPercentage`

Percentage of instances to target. `0` targets exactly one.

**Advanced**

`port`

Port exposed by the JVM agent inside the container.

`9091`

`javaHome`

Value of `JAVA_HOME`. Not required if the Java binary is already on the container's `PATH`.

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

### Stress multiple coresDirect link to heading(stress-multiple-cores)

This example saturates 4 CPU cores inside the JVM of `cf-app` for 60 seconds.

### Target multiple instancesDirect link to heading(target-multiple-instances)

This example saturates 2 CPU cores inside the JVM of 50% of the `cf-app` instances for 30 seconds.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault authenticates to Cloud Foundry and BOSH, locates the target app instance\(s\), attaches an agent to the JVM process via the JVM debug port, and drives `cpu` cores worth of CPU usage inside the JVM for `duration` seconds. The agent is detached on completion and CPU usage returns to baseline.
- Process CPU on the affected instance rises toward 100% of `cpu` cores.
- Application response latencies typically rise; throughput may dip.
- Autoscalers may scale the app out if scale-up thresholds are reached.
- After the fault ends, CPU returns to baseline and latencies recover.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Latency:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert P95 stays within SLO.
- **Instance count:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `cf app <name>` and verify autoscaling behavior.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- The JVM agent is detached at the end of `duration`, releasing CPU pressure.
- If the experiment is aborted, the fault still attempts to detach the agent before exiting.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **JVM process only:** Targets the JVM process inside the container, not the host. Other workloads on the same Diego cell are unaffected.
- **Debug port required:** Requires JVM debug port \(`port`\) reachable inside the container.
- **Workload-dependent recovery:** Recovery time depends on the workload re-establishing its steady state after the stress is removed.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

CF app JVM CPU stress fails with 'JAVA\_HOME not found'

Set the `javaHome` tunable to the absolute path of the JDK on the app container \(for example, `/usr/lib/jvm/openjdk`\). If you do not know the path, run `cf ssh <app> -c 'echo $JAVA_HOME'` from the chaos infrastructure host.

Cannot attach to JVM debug port

Confirm the app exposes a JVM agent on the port you configured \(default `9091`\). For Java buildpack apps, set `JBP_CONFIG_DEBUG: enabled=true,port=9091` as an app env var, restage the app, and retry.

CPU usage does not return to baseline after the experiment

The agent may have failed to detach. Restart the affected app instance: `cf restart-app-instance <app> <instance-index>`. If the issue persists, restage the app to release any leaked threads.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [CF app JVM memory stress](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-memory-stress.md): Apply heap or non-heap memory pressure instead of CPU stress.
- [CF app JVM trigger GC](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-trigger-gc.md): Force a garbage collection cycle to test pause-time behavior.

| [Previous CF App Container Kill](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-container-kill.md) | [Next CF App JVM Memory Stress](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-memory-stress.md) |

Last updated 12 days ago

Was this helpful?
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-jvm-cpu-stress
 labels:
  name: app-jvm-cpu-stress
spec:
 cfAppJVMChaos/inputs:
  duration: 60s
  deploymentModel: model-2
  faultInjectorLocation: vSphere
  app: cf-app
  organization: dev-org
  space: dev-space
  boshDeployment: cf
  cpu: 4
```
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-jvm-cpu-stress
 labels:
  name: app-jvm-cpu-stress
spec:
 cfAppJVMChaos/inputs:
  duration: 30s
  deploymentModel: model-2
  faultInjectorLocation: vSphere
  app: cf-app
  organization: dev-org
  space: dev-space
  boshDeployment: cf
  cpu: 2
  instanceAffectedPercentage: 50
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CF app JVM CPU stress drives high CPU usage inside the JVM process of one or more instances of a Java-based `app` in `organization`/`space`. The stress lasts for `duration` seconds and is then released.

Use CF app JVM CPU stress to validate how the application, the CF platform, and downstream consumers behave under sustained JVM CPU pressure: whether response latencies stay within SLO, whether the JVM's autoscaling decisions are sensible, whether the platform scales additional instances, and whether alerts fire only when the workload actually degrades.

Property

Value

**Fault ID**

`cf-app-jvm-cpu-stress`

**Target**

Java app instances on Cloud Foundry

**Failure type**

Resource

**Chaos infrastructure**

Linux

**Supported environments**

Java apps in all . Non-Java apps are not supported.

**Reversible**

Yes. The fault detaches its JVM agent and releases the CPU when it ends.