---
title: "cf-app-network-corruption"
path: /resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-corruption.md
depth: 4
in_degree: 3
out_degree: 8
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Retransmission overhead:** Quantify how TCP retransmissions due to corruption affect end-to-end latency.
- **Parser robustness:** Test that protocol parsers reject malformed frames cleanly rather than crashing.
- **Retry budgets:** Confirm application retries do not amplify the slowdown.
- **Network monitoring:** Validate that L4 monitoring detects elevated retransmission rates and alerts within SLA.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Linux chaos infrastructure installed in one of the , with network access to the Cloud Foundry API and UAA endpoints.
- **CF and BOSH credentials:** The `CF_*`, `UAA_SERVER_ENDPOINT`, and `BOSH_*` credentials are configured on the chaos infrastructure host. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to set them.
- **Target identifiers:** You know the `organization`, `space`, `app`, and the `boshDeployment`.
- **Network interface:** You know the interface name inside the container \(typically `eth0`\).
- **Destinations:** You know the host\(s\), IP range\(s\), or port\(s\) to affect. Leave blank to affect all egress.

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

Configure the following tunables when you add CF app network corruption to an experiment in Chaos Studio.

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

App whose egress traffic is corrupted.

**Chaos**

`duration`

Total chaos duration.

`30s`

`packetCorruptionPercentage`

Percentage of egress packets to corrupt \(0-100\).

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

### Corrupt traffic to one downstreamDirect link to heading(corrupt-traffic-to-one-downstream)

This example corrupts 30% of the egress packets on `eth0` from `cf-app` to `payments-api.internal` for 60 seconds.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault authenticates to Cloud Foundry and BOSH, locates the target app instance\(s\), and installs a traffic-shaping rule on `networkInterface` inside the container's network namespace that corrupts `packetCorruptionPercentage`% of packets matching the configured destinations/ports. The rule is removed when `duration` elapses.
- Corrupted packets are discarded by the receiver's TCP stack, triggering retransmissions.
- Effective throughput drops; round-trip time rises.
- Application-level error rate may rise if retries exhaust the configured budget.
- After the fault ends, network behavior returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Caller latency and error rate:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on the app or its dependency.
- **TCP retransmissions:** Inspect host-level network metrics on the cell hosting the affected instance.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- The traffic-shaping rule is removed at the end of `duration`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Egress only:** Operates on the egress side only.
- **Checksum-dependent detection:** Corruption is applied to the payload bytes; the receiver's checksum check rejects the packet. Protocols without a checksum \(rare\) may not detect the corruption.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

CF app network corruption causes no observable effect

Confirm `networkInterface` matches the interface inside the container. Confirm destination filters match traffic that is actually flowing. Inspect TCP retransmission counters on the cell to verify the rule is active.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [CF app network loss](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-loss.md): Drop packets cleanly instead of corrupting them.
- [CF app network duplication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-duplication.md): Duplicate packets and test deduplication logic.

| [Previous CF App JVM Trigger GC](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-jvm-trigger-gc.md) | [Next CF App Network Duplication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-duplication.md) |

Last updated 12 days ago

Was this helpful?
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-network-corruption
 labels:
  name: app-network-corruption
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
  packetCorruptionPercentage: 30
  destinationHosts: payments-api.internal
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CF app network corruption corrupts `packetCorruptionPercentage` percent of egress packets from one or more instances of `app`. You can restrict the corruption to specific destination hosts, IP ranges, source ports, or destination ports. The fault lasts for `duration` seconds.

Use CF app network corruption to validate TCP-level resilience, protocol parsers, and application retry budgets in conditions that look like a flaky NIC or a flapping fiber. Corrupted packets are typically discarded by the receiver's stack, triggering retransmissions and longer round-trip times.

Property

Value

**Fault ID**

`cf-app-network-corruption`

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