---
title: "cf-app-stop"
path: /resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-stop.md
depth: 4
in_degree: 3
out_degree: 8
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Outage absorption:** Validate that consumers \(gateways, other apps\) handle the stopped app cleanly: retries, fallbacks, circuit breakers.
- **Platform recovery:** Confirm Cloud Foundry brings the app back to a healthy state when the fault re-starts it.
- **Alert fidelity:** Verify health-check based alerts \(`/health`, route probes\) fire inside the alerting SLA.
- **Runbook validation:** Practice the on-call response to a CF app outage in a controlled window.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Linux chaos infrastructure installed in one of the , with network access to the Cloud Foundry API and UAA endpoints.
- **CF credentials:** `CF_API_ENDPOINT`, `CF_USERNAME`, `CF_PASSWORD`, and `UAA_SERVER_ENDPOINT` are configured on the chaos infrastructure host. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to set them.
- **Target identifiers:** You know the `organization`, `space`, and `app` name as registered in CF.

### PermissionsDirect link to heading(permissions)

**On Cloud Foundry.** The CF user authenticating as `CF_USERNAME` needs both read and write scopes on the target app:

Action

Required role \(any\)

Required OAuth scope \(any\)

List apps the user can access

`SpaceDeveloper`, `SpaceAuditor`, `OrgManager`, or `OrgAuditor`

`cloud_controller.read`, `cloud_controller.global_auditor`, `cloud_controller.admin`

Stop the target app \(set state to `STOPPED`\)

`SpaceDeveloper` in the app's space

`cloud_controller.write`, `cloud_controller.admin`

Start the target app \(set state to `STARTED`\)

Go to [Cloud Foundry fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/permissions.md) for the combined permissions that cover every Cloud Foundry fault.

### AuthenticationDirect link to heading(authentication)

The fault signs in to the Cloud Foundry API with `CF_USERNAME` and `CF_PASSWORD`. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to configure them on the chaos infrastructure host.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add CF app stop to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`organization`

Cloud Foundry organization that owns the target app.

`space`

CF space within the organization.

`app`

Name of the app to stop.

**Chaos**

`duration`

Total chaos duration. The app stays stopped for this period before it is restarted.

`30s`

`rampTime`

Wait period in seconds before and after the fault. Go to .

`0`

**Advanced**

`faultInjectorLocation`

Where the fault-injector runs relative to the chaos infrastructure. Supports `local` and `vSphere`. Go to .

`local`

`faultInjectorPort`

Local port used by the fault-injector. If unavailable, a random port in `50320-51320` is picked. Go to .

`50320`

`skipSSLValidation`

Skip SSL validation when calling CF APIs. Go to .

`false`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

### Fault injector locationDirect link to heading(fault-injector-location)

The `faultInjectorLocation` input determines where the fault-injector utility runs:
- `local`: Runs on the same host as the chaos infrastructure. Use this when the chaos infrastructure host can reach the CF API directly.
- `vSphere`: Runs on a remote vSphere-managed VM. Use this when the chaos infrastructure is deployed separately from the network path that reaches CF.

### Skip SSL validationDirect link to heading(skip-ssl-validation)

Set `skipSSLValidation: true` when calling a CF API that uses a self-signed or internal CA certificate.

### Fault injector portDirect link to heading(fault-injector-port)

Set `faultInjectorPort` to override the default `50320`. If the chosen port is already in use, the fault-injector picks a random port in `50320-51320`.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault authenticates to the Cloud Foundry API, locates the app in `organization`/`space`, sets its state to `STOPPED`, waits `duration` seconds, and then sets the state back to `STARTED`. Recovery completes when CF reports the app `STARTED` and healthy.
- The app's CF status transitions to `STOPPED`; its instances are drained and removed.
- Requests routed to the app fail \(typically 502/503 from the CF router\) until the fault re-starts the app.
- After the fault ends, CF starts the app and health checks return successful before traffic is restored.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **App availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) against a public route on the app.
- **Downstream errors:** Probe a consumer that depends on the app; assert it returns its expected fallback response, not a 5xx.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- The fault re-starts the app automatically when `duration` elapses.
- If the experiment is aborted, the fault still attempts to start the app before exiting.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Whole app only:** Stops the entire app, not individual instances. To affect a subset, use [CF app container kill](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-container-kill.md) with `instanceAffectedPercentage`.
- **Started app required:** The app must already be in `STARTED` state at experiment start.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

CF app stop fails with 'app not found'

Verify the `organization`, `space`, and `app` values match what is registered in Cloud Foundry \(case-sensitive\). Run `cf app <app>` from the chaos infrastructure host to confirm visibility under the same CF user.

CF API call fails with TLS certificate error

If your CF API uses a self-signed or internal CA certificate, set `skipSSLValidation: true` on the fault, or install the trusted CA on the chaos infrastructure host.

App is still STOPPED after the experiment ends

The fault attempts to restart the app on cleanup. If the start failed \(for example, due to insufficient memory in the org/space quota\), start the app manually with `cf start <app>` and investigate the platform logs.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [CF app container kill](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-container-kill.md): Kill a single app container instance instead of stopping the whole app.
- [CF app route unmap](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-route-unmap.md): Disconnect the app from its route without stopping the app itself.

| [Previous CF App Route Unmap](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-route-unmap.md) | [Next Load](../../../../resilience-testing/chaos-testing/chaos-faults/load.md) |

Last updated 12 days ago

Was this helpful?
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-stop
 labels:
  name: app-stop
spec:
 cfAppStop/inputs:
  duration: 30s
  faultInjectorLocation: vSphere
  app: cf-app
  organization: dev-org
  space: dev-space
```
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-stop
 labels:
  name: app-stop
spec:
 cfAppStop/inputs:
  duration: 30s
  faultInjectorLocation: vSphere
  app: cf-app
  organization: dev-org
  space: dev-space
  skipSSLValidation: true
```
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-stop
 labels:
  name: app-stop
spec:
 cfAppStop/inputs:
  duration: 30s
  faultInjectorLocation: local
  app: cf-app
  organization: dev-org
  space: dev-space
  faultInjectorPort: 50331
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CF app stop stops the target app \(`app` in `organization`/`space`\) for `duration` seconds, then starts it back up. It exercises how the Cloud Foundry platform, upstream routers, and downstream consumers behave when an app is gracefully taken offline and brought back.

Use CF app stop to validate disaster-recovery behaviors such as the platform restarting the app, the router rejecting traffic during the outage, blue/green peers absorbing requests, and alerting firing inside SLA.

Property

Value

**Fault ID**

`cf-app-stop`

**Target**

Cloud Foundry apps

**Failure type**

State

**Chaos infrastructure**

Linux

**Supported environments**

All

**Reversible**

Yes. The fault starts the app again when it ends.