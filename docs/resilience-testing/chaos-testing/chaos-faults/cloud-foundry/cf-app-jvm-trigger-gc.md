---
title: "cf-app-jvm-trigger-gc"
path: /resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-trigger-gc.md
depth: 4
in_degree: 4
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Pause-time validation:** Measure the worst-case stop-the-world pause and assert it stays within the latency SLO.
- **Health check tuning:** Confirm liveness/readiness probes do not falsely fail during a full GC.
- **Tail latency:** Quantify the P99/P999 latency cost of a full GC in production-shaped traffic.
- **Memory leak triage:** Combined with metrics, distinguish a true leak from healthy memory churn.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Linux chaos infrastructure installed in one of the , with network access to the Cloud Foundry API and UAA endpoints.
- **CF and BOSH credentials:** The `CF_*`, `UAA_SERVER_ENDPOINT`, and `BOSH_*` credentials are configured on the chaos infrastructure host. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to set them.
- **Target identifiers:** You know the `organization`, `space`, `app`, and the `boshDeployment` that manages the cluster.
- **Java app:** The target app exposes a JVM agent on `port` \(default `9091`\).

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

Configure the following tunables when you add CF app JVM trigger GC to an experiment in Chaos Studio.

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

Java app whose JVM is targeted.

**Chaos**

`duration`

Total chaos duration.

`30s`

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

### Trigger GC on multiple instancesDirect link to heading(trigger-gc-on-multiple-instances)

This example triggers a full garbage collection on all \(100%\) of the `cf-app` instances and holds the chaos window for 30 seconds.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault authenticates to Cloud Foundry and BOSH, locates the target app instance\(s\), attaches an agent to the JVM via the debug port, and invokes a full garbage collection cycle on the affected instance. The fault then holds the chaos window for `duration` seconds before exiting.
- The JVM pauses briefly \(typically tens to hundreds of milliseconds depending on heap size and collector\).
- Tail latencies on in-flight requests rise during the pause.
- After the GC completes, heap usage drops sharply and latencies return to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **GC pause:** Inspect JVM GC logs or metrics for a full collection event matching the experiment window.
- **Tail latency:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert P99 stays within SLO.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- The JVM resumes normal operation immediately after the GC cycle completes.
- The agent is detached at the end of `duration`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Single GC cycle:** Triggers a single full GC per affected instance; not a sustained pressure load \(use [CF app JVM memory stress](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-memory-stress.md) for that\).
- **Collector-dependent pause:** Pause time is determined by the JVM's collector and heap size, not by the fault.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

CF app JVM trigger GC fails to attach to the JVM

Confirm the app exposes a JVM agent on the configured port \(default `9091`\). For Java buildpack apps, set `JBP_CONFIG_DEBUG: enabled=true,port=9091` as an app env var and restage.

No GC pause was observed

Some collectors \(for example, G1, ZGC\) may complete a full GC quickly enough that no perceptible pause appears in your probes. Verify the cycle ran by checking the JVM GC logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [CF app JVM memory stress](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-memory-stress.md): Apply sustained memory pressure that may itself trigger GCs.
- [CF app JVM CPU stress](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-cpu-stress.md): Apply CPU pressure inside the JVM.

| [Previous CF App JVM Modify Return](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-modify-return.md) | [Next CF App Network Corruption](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-corruption.md) |

Last updated 12 days ago

Was this helpful?
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-jvm-trigger-gc
 labels:
  name: app-jvm-trigger-gc
spec:
 cfAppJVMChaos/inputs:
  duration: 30s
  deploymentModel: model-2
  faultInjectorLocation: vSphere
  app: cf-app
  organization: dev-org
  space: dev-space
  boshDeployment: cf
  instanceAffectedPercentage: 100
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CF app JVM trigger GC forces a full garbage-collection cycle inside the JVM of one or more instances of a Java-based `app`. The cycle runs once per affected instance; the fault holds the chaos window for `duration` seconds before exiting.

Use CF app JVM trigger GC to surface tail-latency regressions caused by long GC pauses, validate that long pauses do not trigger health-check failures or cascading retries, and test alert thresholds tuned around GC behavior.

Property

Value

**Fault ID**

`cf-app-jvm-trigger-gc`

**Target**

Java app instances on Cloud Foundry

**Failure type**

Application

**Chaos infrastructure**

Linux

**Supported environments**

Java apps in all . Non-Java apps are not supported.

**Reversible**

Yes. The garbage collection cycle completes on its own, and the fault detaches its JVM agent when it ends.