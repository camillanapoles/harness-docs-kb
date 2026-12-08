---
title: "cf-app-network-latency"
path: /resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-latency.md
depth: 4
in_degree: 3
out_degree: 8
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Slow downstream rehearsal:** Simulate a slow database or third-party API and validate the app's timeout configuration.
- **Tail-latency budget:** Measure how an extra 100/500/1000 ms downstream impacts the user-visible P99.
- **Geo-latency simulation:** Approximate cross-region call latency to test caching and locality decisions.
- **Targeted partition:** Slow traffic only to a specific dependency without affecting the rest of the app.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Linux chaos infrastructure installed in one of the , with network access to the Cloud Foundry API and UAA endpoints.
- **CF and BOSH credentials:** The `CF_*`, `UAA_SERVER_ENDPOINT`, and `BOSH_*` credentials are configured on the chaos infrastructure host. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to set them.
- **Target identifiers:** You know the `organization`, `space`, `app`, and the `boshDeployment`.
- **Network interface:** You know the interface name inside the container \(typically `eth0`\).
- **Destinations:** You know the host\(s\), IP range\(s\), or port\(s\) you want to slow down. Leave blank to affect all egress.

### PermissionsDirect link to heading(permissions)

Action

Requirement

List apps the CF user can access

`SpaceDeveloper`, `SpaceAuditor`, `OrgManager`, or `OrgAuditor`; scopes `cloud_controller.read` or `cloud_controller.admin`

List BOSH deployments

BOSH user with `bosh.read` scope

SSH to a Diego cell via BOSH

BOSH UAA token with `bosh.ssh` or `bosh.admin` scope

Apply traffic-shaping rules inside the target container's namespace

Operator with `sudo` or root on the cell host

Go to [Cloud Foundry fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/permissions.md) for the combined permissions that cover every Cloud Foundry fault.

### AuthenticationDirect link to heading(authentication)

The fault signs in to the Cloud Foundry API with `CF_USERNAME` and `CF_PASSWORD`, and to the BOSH director with `BOSH_CLIENT` and `BOSH_CLIENT_SECRET`. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to configure them on the chaos infrastructure host.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add CF app network latency to an experiment in Chaos Studio.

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

App whose egress traffic is delayed.

**Chaos**

`duration`

Total chaos duration.

`30s`

`networkLatency`

Added latency in milliseconds.

`2000`

`jitter`

Random variation around `networkLatency`, in milliseconds.

`0`

`rampTime`

Wait period in seconds before and after the fault.

**Targeting**

`networkInterface`

Network interface inside the container.

`eth0`

`destinationHosts`

Comma-separated list of hostnames to affect. Leave empty to affect all egress.

`""`

`destinationIPs`

Comma-separated list of destination IPs or CIDRs to affect.

`""`

`sourcePorts`

Comma-separated list of source ports to affect \(egress from these ports\).

`""`

`destinationPorts`

Comma-separated list of destination ports to affect.

`""`

`instanceAffectedPercentage`

Percentage of instances to target. `0` targets exactly one.

**Advanced**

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

### Slow only one downstreamDirect link to heading(slow-only-one-downstream)

This example adds 500 milliseconds of latency, with 100 milliseconds of jitter, to egress traffic on `eth0` from `cf-app` to `payments-api.internal` for 60 seconds.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault authenticates to Cloud Foundry and BOSH, locates the target app instance\(s\), and installs a traffic-shaping rule on `networkInterface` inside the container's network namespace that delays packets matching the configured destinations/ports by `networkLatency` ms \(±`jitter`\). The rule is removed when `duration` elapses.
- TCP round-trip times to the affected destinations rise by approximately `networkLatency` ms.
- Caller-side response times reflect the added delay; retries may stack if timeouts are too short.
- Throughput typically falls in proportion to the added round-trip time.
- After the fault ends, latency returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **App latency:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a public route.
- **Downstream metrics:** Inspect the app's outbound call metrics \(response time histograms\) for the affected dependency.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- The traffic-shaping rule is removed at the end of `duration`.
- If the experiment is aborted, the fault still attempts to remove the rule before exiting.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Egress only:** Operates on the egress side of the affected instance only. Ingress traffic is not delayed.
- **Unfiltered egress affected:** Without a destination filter \(`destinationHosts`, `destinationIPs`, or port filters\), ALL egress is affected, which may also slow control-plane health checks.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

CF app network latency causes no observable delay

Confirm `networkInterface` matches the interface inside the container \(`cf ssh <app> -c 'ip a'`\). Confirm `destinationHosts` or `destinationIPs` actually match the traffic you want to slow.

App health checks fail during the experiment

Without destination filters, control-plane traffic is also delayed. Add `destinationHosts` or `destinationIPs` to scope the delay to your dependency only.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [CF app network loss](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-loss.md): Drop packets instead of delaying them.
- [CF app JVM method latency](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-method-latency.md): Add latency at a specific Java method instead of the network.

| [Previous CF App Network Duplication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-duplication.md) | [Next CF App Network Loss](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-loss.md) |

Last updated 12 days ago

Was this helpful?
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-network-latency
 labels:
  name: app-network-latency
spec:
 cfAppNetworkChaos/inputs:
  duration: 60s
  deploymentModel: model-2
  faultInjectorLocation: vSphere
  app: cf-app
  organization: dev-org
  space: dev-space
  boshDeployment: cf
  networkInterface: eth0
  networkLatency: 500
  jitter: 100
  destinationHosts: payments-api.internal
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CF app network latency adds `networkLatency` milliseconds of delay \(with optional `jitter`\) on the egress traffic of one or more app instances of `app` in `organization`/`space`. You can restrict the delay to specific destination hosts, IP ranges, source ports, or destination ports. The fault lasts for `duration` seconds.

Use CF app network latency to simulate a slow downstream dependency at the network layer, validate timeouts and retries inside the app, and quantify the end-to-end latency cost contributed by a single slow link.

Property

Value

**Fault ID**

`cf-app-network-latency`

**Target**

App instances on Cloud Foundry

**Failure type**

Network

**Chaos infrastructure**

Linux

**Supported environments**

All , on BOSH-managed Diego cells

**Reversible**

Yes. The fault removes its traffic-shaping rule when it ends.