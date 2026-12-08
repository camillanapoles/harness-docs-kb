---
title: "cf-app-network-loss"
path: /resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-loss.md
depth: 4
in_degree: 4
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Retry resilience:** Confirm the app retries lost requests within budget instead of giving up immediately or piling on.
- **Timeout tuning:** Validate timeouts are set high enough to absorb the added retransmissions.
- **Circuit-breaker thresholds:** Confirm the breaker opens at the configured loss/error rate.
- **Targeted partition:** Drop traffic only to a specific dependency to test single-dependency failure modes.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Linux chaos infrastructure installed in one of the , with network access to the Cloud Foundry API and UAA endpoints.
- **CF and BOSH credentials:** The `CF_*`, `UAA_SERVER_ENDPOINT`, and `BOSH_*` credentials are configured on the chaos infrastructure host. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to set them.
- **Target identifiers:** You know the `organization`, `space`, `app`, and the `boshDeployment`.
- **Network interface:** You know the interface name inside the container \(typically `eth0`\).
- **Destinations:** You know the host\(s\), IP range\(s\), or port\(s\) you want to disrupt. Leave blank to affect all egress.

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

Configure the following tunables when you add CF app network loss to an experiment in Chaos Studio.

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

App whose egress traffic loses packets.

**Chaos**

`duration`

Total chaos duration.

`30s`

`packetLossPercentage`

Percentage of egress packets to drop \(0-100\).

`100`

`rampTime`

Wait period in seconds before and after the fault.

`0`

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

Comma-separated list of source ports to affect.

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

### Drop 50% of traffic to one downstreamDirect link to heading(drop-50-of-traffic-to-one-downstream)

This example drops 50% of the egress packets on `eth0` from `cf-app` to `payments-api.internal` for 60 seconds.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault authenticates to Cloud Foundry and BOSH, locates the target app instance\(s\), and installs a traffic-shaping rule on `networkInterface` inside the container's network namespace that drops `packetLossPercentage`% of packets matching the configured destinations/ports. The rule is removed when `duration` elapses.
- TCP connections to affected destinations experience retransmissions; round-trip time may rise.
- Application-level retries fire if configured; otherwise requests fail with timeout or connection-reset errors.
- After the fault ends, packet loss returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Caller error rate:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert error rate stays within SLO.
- **TCP retransmissions:** Inspect host-level network metrics on the cell hosting the affected instance.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- The traffic-shaping rule is removed at the end of `duration`.
- If the experiment is aborted, the fault still attempts to remove the rule before exiting.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Egress only:** Operates on the egress side only. Ingress packet loss is not simulated.
- **Unfiltered egress affected:** Without a destination filter, ALL egress traffic loses packets, which can break control-plane communication.
- **Full loss is an outage:** At `packetLossPercentage: 100`, the destination is effectively unreachable; use [CF app stop](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-stop.md) or [CF app route unmap](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-route-unmap.md) for cleaner outage simulation.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

CF app network loss causes no observable failures

Confirm `packetLossPercentage` is set \(the default of `100` drops all matching traffic\). Confirm `networkInterface` matches the interface inside the container. Confirm destination filters match actual traffic.

App becomes completely unreachable during the experiment

With no destination filters and `packetLossPercentage` of `100`, all egress \(including health checks and platform calls\) is dropped. Add `destinationHosts` or `destinationIPs` to scope the loss to your dependency.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [CF app network latency](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-latency.md): Delay packets instead of dropping them.
- [CF app network corruption](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-corruption.md): Corrupt packets so the receiver discards them.

| [Previous CF App Network Latency](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-latency.md) | [Next CF App Route Unmap](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-route-unmap.md) |

Last updated 12 days ago

Was this helpful?
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-network-loss
 labels:
  name: app-network-loss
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
  packetLossPercentage: 50
  destinationHosts: payments-api.internal
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CF app network loss drops `packetLossPercentage` percent of egress packets from one or more app instances of `app` in `organization`/`space`. You can restrict the loss to specific destination hosts, IP ranges, source ports, or destination ports. The fault lasts for `duration` seconds.

Use CF app network loss to test how the app and its callers handle a flaky or congested network: TCP retransmissions, application-level retries, timeouts, circuit-breaker decisions, and downstream error propagation.

Property

Value

**Fault ID**

`cf-app-network-loss`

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