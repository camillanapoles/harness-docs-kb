---
title: "cf-app-route-unmap"
path: /resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-route-unmap.md
depth: 4
in_degree: 3
out_degree: 8
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Gateway resilience:** Confirm an upstream gateway or load balancer fails over correctly when one route returns 404 from the CF router.
- **Failover routes:** Validate that secondary routes mapped to the same app continue serving traffic.
- **Consumer behavior:** Test consumer retry, fallback, and circuit-breaker logic when a known endpoint disappears.
- **Operational drills:** Practice the runbook for unintentional route removal.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Linux chaos infrastructure installed in one of the , with network access to the Cloud Foundry API and UAA endpoints.
- **CF credentials:** `CF_API_ENDPOINT`, `CF_USERNAME`, `CF_PASSWORD`, and `UAA_SERVER_ENDPOINT` are configured on the chaos infrastructure host. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to set them.
- **Target identifiers:** You know the `organization`, `space`, `app`, `host`, and \(if non-root\) `path` and `port` of the route to unmap.
- **Route mapping exists:** The route is currently mapped to the app \(run `cf routes` to confirm\).

### PermissionsDirect link to heading(permissions)

Action

Required role

Required OAuth scope

List apps and routes the user can access

`SpaceDeveloper`, `SpaceAuditor`, `OrgManager`, or `OrgAuditor`

`cloud_controller.read` or `cloud_controller.admin`

Unmap and re-map the route

`SpaceDeveloper` in the app's space

`cloud_controller.write` or `cloud_controller.admin`

Go to [Cloud Foundry fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/permissions.md) for the combined permissions that cover every Cloud Foundry fault.

### AuthenticationDirect link to heading(authentication)

The fault signs in to the Cloud Foundry API with `CF_USERNAME` and `CF_PASSWORD`. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to configure them on the chaos infrastructure host.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add CF app route unmap to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`organization`

CF organization that owns the app.

`space`

CF space within the organization.

`app`

Name of the app whose route is unmapped.

`host`

Host \(subdomain\) component of the route to unmap. For example, `my-app` for `my-app.apps.example.com`.

**Chaos**

`duration`

Total chaos duration. The route is re-mapped after this period.

`30s`

`rampTime`

Wait period in seconds before and after the fault.

`0`

**Targeting**

`path`

Path component of the route. Leave empty to target the root route.

`""`

`port`

TCP port of the route. Required only for TCP routes.

`""`

**Advanced**

`faultInjectorLocation`

Where the fault-injector runs. Supports `local` and `vSphere`.

`local`

`faultInjectorPort`

Local port used by the fault-injector.

`50320`

`skipSSLValidation`

Skip SSL validation when calling CF APIs.

`false`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.

### Unmap a path-based routeDirect link to heading(unmap-a-path-based-route)

This example unmaps the route with host `my-app` and path `/api/v1` from `cf-app` for 60 seconds.

### Unmap a TCP routeDirect link to heading(unmap-a-tcp-route)

This example unmaps the TCP route with host `my-app` on port `1024` from `cf-app` for 30 seconds.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault authenticates to Cloud Foundry, locates the route specified by `host`/`path`/`port` mapped to `app`, calls the CF API to unmap it, waits `duration` seconds, then re-maps the same route. Consumers hitting the route during the fault receive 404 from the CF router because the route no longer points at any app.
- Requests to the unmapped route receive `404 Not Found` from the Cloud Foundry router.
- The app itself continues to serve other routes normally.
- After the fault ends, the route is re-mapped and requests succeed again.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Route reachability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the route under test and assert the expected failure mode during the chaos window.
- **Secondary route health:** Probe alternative routes mapped to the same app and confirm they keep returning 2xx.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- The fault re-maps the route automatically when `duration` elapses.
- If the experiment is aborted, the fault still attempts to re-map the route on exit.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Single route only:** Affects only the specific route identified by `host`/`path`/`port`. Other routes on the same app are unaffected.
- **Mapping, not definition:** The fault does not delete the route from CF, only its mapping to the app. The route definition itself remains.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

CF app route unmap fails with 'route not found'

Run `cf routes` from the chaos infrastructure host as `CF_USERNAME` and confirm the `host`/`path`/`port` combination is currently mapped to the app. The host must be the subdomain only \(not the full FQDN\).

Route was not re-mapped after the experiment ended

The fault attempts a re-map on cleanup. If it failed, manually re-map with `cf map-route <app> <domain> --hostname <host> --path <path>`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [CF app stop](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-stop.md): Stop the entire app rather than only its route.
- [CF app container kill](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-container-kill.md): Kill a container instance instead of unmapping a route.

| [Previous CF App Network Loss](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-loss.md) | [Next CF App Stop](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-stop.md) |

Last updated 12 days ago

Was this helpful?
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-route-unmap
 labels:
  name: app-route-unmap
spec:
 cfAppRouteUnmap/inputs:
  duration: 60s
  faultInjectorLocation: local
  app: cf-app
  organization: dev-org
  space: dev-space
  host: my-app
  path: /api/v1
```
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-route-unmap
 labels:
  name: app-route-unmap
spec:
 cfAppRouteUnmap/inputs:
  duration: 30s
  faultInjectorLocation: local
  app: cf-app
  organization: dev-org
  space: dev-space
  host: my-app
  port: "1024"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CF app route unmap detaches a specific route \(`host`, `path`, optional `port`\) from `app` in `organization`/`space` for `duration` seconds, then re-maps it. The app itself keeps running; only its inbound route is disrupted.

Use CF app route unmap to validate how consumers behave when an app stops being reachable via one of its routes: gateway retries, fallback responses, alerting on 404s from the router, and DNS-level fallbacks.

Property

Value

**Fault ID**

`cf-app-route-unmap`

**Target**

Routes of Cloud Foundry apps

**Failure type**

Configuration

**Chaos infrastructure**

Linux

**Supported environments**

All

**Reversible**

Yes. The fault maps the route to the app again when it ends.