---
title: "cf-app-container-kill"
path: /resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-container-kill.md
depth: 4
in_degree: 4
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Instance loss resilience:** Confirm peer instances absorb traffic when one container is killed.
- **Platform self-healing:** Validate Cloud Foundry's Diego scheduler restarts the instance inside its expected window.
- **Connection draining:** Verify in-flight requests on the killed instance fail cleanly \(not silently hang\) and clients retry.
- **Alert tuning:** Tune health-check thresholds so single-instance failures do not page on-call.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Linux chaos infrastructure installed in one of the , with network access to the Cloud Foundry API and UAA endpoints.
- **CF and BOSH credentials:** The `CF_*`, `UAA_SERVER_ENDPOINT`, and `BOSH_*` credentials are configured on the chaos infrastructure host. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to set them.
- **Target identifiers:** You know the `organization`, `space`, and `app` name, and the `boshDeployment` that manages the CF cluster \(find with `bosh deployments`\).
- **Multiple instances recommended:** The app runs more than one instance, so the experiment can validate peer absorption.

### PermissionsDirect link to heading(permissions)

Action

Requirement

List apps the CF user can access

`SpaceDeveloper`, `SpaceAuditor`, `OrgManager`, or `OrgAuditor`; scopes `cloud_controller.read` or `cloud_controller.admin`

List BOSH deployments

BOSH user with `bosh.read` scope \(typically `admin` or a read-only operator\)

Establish a BOSH SSH session to a Diego cell

BOSH UAA token with `bosh.ssh` or `bosh.admin` scope

Locate and terminate the target container on the cell

Operator with SSH and `sudo` on the cell host

Go to [Cloud Foundry fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/permissions.md) for the combined permissions that cover every Cloud Foundry fault.

### AuthenticationDirect link to heading(authentication)

The fault signs in to the Cloud Foundry API with `CF_USERNAME` and `CF_PASSWORD`, and to the BOSH director with `BOSH_CLIENT` and `BOSH_CLIENT_SECRET`. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to configure them on the chaos infrastructure host.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add CF app container kill to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`deploymentModel`

Linux chaos infrastructure placement model. One of `model-1` or `model-2`. For `model-1`, `boshDeployment` and `faultInjectorLocation` are not required. Go to .

`organization`

CF organization that owns the app.

`space`

CF space within the organization.

`app`

App whose container instance is targeted.

**Chaos**

`duration`

Total chaos duration.

`30s`

`signal`

Termination signal sent to the container's main process.

`SIGKILL`

`rampTime`

Wait period in seconds before and after the fault.

`0`

**Targeting**

`instanceAffectedPercentage`

Percentage of app instances to target. Default of `0` means exactly one instance. Go to .

**Advanced**

`boshDeployment`

BOSH deployment name that manages the Diego cells. Required for `deploymentModel: model-2`.

`""`

`faultInjectorLocation`

Where the fault-injector runs. Supports `local` and `vSphere`. Required for `deploymentModel: model-2`.

`local`

`faultInjectorPort`

Local port used by the fault-injector. If unavailable, a random port in `50320-51320` is chosen.

`50320`

`skipSSLValidation`

Skip SSL validation when calling CF APIs.

`false`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

### Instance affected percentageDirect link to heading(instance-affected-percentage)

`instanceAffectedPercentage` controls how many instances of the app are targeted. The default `0` translates to exactly one instance. Set a value between `1` and `100` to target a percentage of the running instances.

### SignalDirect link to heading(signal)

`signal` controls how the container's main process is terminated. Use `SIGKILL` to simulate an abrupt crash, `SIGTERM` to test graceful shutdown handling.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault authenticates to Cloud Foundry and BOSH, identifies the Diego cell that hosts the target app instance\(s\), terminates the container holding the instance using the configured `signal`, then waits for Cloud Foundry to reschedule the instance. The fault exits once the reschedule completes or `duration` elapses.
- The targeted instance disappears from the app's instance list briefly; CF marks it `CRASHED` then `STARTING`.
- The CF router stops sending requests to the killed instance until it returns to `RUNNING`.
- Peer instances absorb traffic during the rescheduling window.
- After recovery, the app's instance count returns to the configured value.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **App health:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a route mapped to the app and assert a healthy 2xx response throughout the experiment.
- **Instance count:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `cf app <name>` and assert the instance count matches the desired state after recovery.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- CF automatically reschedules the killed instance. No manual cleanup is needed.
- If the platform fails to reschedule within `duration`, investigate the Diego scheduler logs and the app's resource quotas.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Platform-driven restart:** The killed container is restarted by Cloud Foundry, not by the fault itself. Recovery time depends on the cluster's scheduling capacity.
- **Single-instance downtime:** With `instanceAffectedPercentage: 100` and an app that runs a single instance, brief downtime is expected \(no peers to absorb traffic\).
- **BOSH access required:** Requires BOSH access; standalone Diego deployments without BOSH are not supported.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

CF app container kill fails to locate the target instance

Verify `boshDeployment` matches an entry in the output of `bosh deployments`. Run `cf app <app> --guid` to confirm the app exists in the given `organization`/`space`.

BOSH SSH session is rejected

Confirm the BOSH UAA client has the `bosh.ssh` \(or `bosh.admin`\) scope. Re-issue `BOSH_CLIENT_SECRET` if the existing token has expired. Go to [Cloud Foundry fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/permissions.md) for the roles and scopes each fault needs. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to check the credentials.

App stays in CRASHED state after the fault ends

The platform attempted a restart and the app did not recover. Run `cf logs <app> --recent` to inspect crash output, then check Diego scheduler logs and the org/space quota.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [CF app stop](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-stop.md): Stop the whole app instead of a single instance.
- [CF app route unmap](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-route-unmap.md): Disconnect the app from its route without touching containers.

| [Previous Cloud Foundry Fault Permissions](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/permissions.md) | [Next CF App JVM CPU Stress](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-cpu-stress.md) |

Last updated 12 days ago

Was this helpful?
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-container-kill
 labels:
  name: app-container-kill
spec:
 cfAppContainerKill/inputs:
  duration: 30s
  deploymentModel: model-2
  faultInjectorLocation: vSphere
  app: cf-app
  organization: dev-org
  space: dev-space
  boshDeployment: cf
  instanceAffectedPercentage: 50
```
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-container-kill
 labels:
  name: app-container-kill
spec:
 cfAppContainerKill/inputs:
  duration: 30s
  deploymentModel: model-2
  faultInjectorLocation: vSphere
  app: cf-app
  organization: dev-org
  space: dev-space
  boshDeployment: cf
  signal: SIGTERM
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CF app container kill terminates the container holding one or more instances of `app` in `organization`/`space`. Cloud Foundry detects the missing instance and restarts it elsewhere in the Diego cluster, exercising the platform's self-healing behavior.

Use CF app container kill to validate how the application and its consumers behave when an individual app instance disappears: whether peers absorb the load, whether the app rejoins the route map cleanly, whether SLOs hold during the rescheduling window, and whether alerts fire only when the platform fails to recover.

Property

Value

**Fault ID**

`cf-app-container-kill`

**Target**

App instances on Cloud Foundry

**Failure type**

State

**Chaos infrastructure**

Linux

**Supported environments**

All , on BOSH-managed Diego cells

**Reversible**

Yes. Cloud Foundry reschedules the killed instances.