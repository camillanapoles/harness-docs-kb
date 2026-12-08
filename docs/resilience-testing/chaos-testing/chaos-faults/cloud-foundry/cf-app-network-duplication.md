---
title: "cf-app-network-duplication"
path: /resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-duplication.md
depth: 4
in_degree: 2
out_degree: 7
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Idempotency check:** Confirm that duplicated requests do not cause double writes, double charges, or double messages.
- **Deduplication logic:** Validate the deduplication keys used by message-bus consumers actually work.
- **Protocol behavior:** Test that the receiver tolerates duplicate TCP segments without performance regression.
- **Observability:** Verify duplicate-request counts surface in metrics with the right tags.
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Linux chaos infrastructure installed in one of the , with network access to the Cloud Foundry API and UAA endpoints.
- **CF and BOSH credentials:** The `CF_*`, `UAA_SERVER_ENDPOINT`, and `BOSH_*` credentials are configured on the chaos infrastructure host. Go to [Cloud Foundry fault authentication](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/authentication.md) to set them.
- **Target identifiers:** You know the `organization`, `space`, `app`, and the `boshDeployment`.
- **Network interface:** You know the interface name inside the container \(typically `eth0`\).
- **Destinations:** You know the host\(s\), IP range\(s\), or port\(s\) to affect.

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

Configure the following tunables when you add CF app network duplication to an experiment in Chaos Studio.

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

App whose egress traffic is duplicated.

**Chaos**

`duration`

Total chaos duration.

`30s`

`packetDuplicationPercentage`

Percentage of egress packets to duplicate \(0-100\).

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

### Duplicate UDP traffic to a metric collectorDirect link to heading(duplicate-udp-traffic-to-a-metric-collector)

This example duplicates 50% of the egress packets on `eth0` from `cf-app` to `10.0.0.42` on port `8125` for 60 seconds.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault authenticates to Cloud Foundry and BOSH, locates the target app instance\(s\), and installs a traffic-shaping rule on `networkInterface` inside the container's network namespace that duplicates `packetDuplicationPercentage`% of packets matching the configured destinations/ports. The rule is removed when `duration` elapses.
- The receiver's TCP stack discards duplicate segments cleanly; throughput on the wire rises.
- For UDP-based protocols, the receiver may observe duplicate datagrams at the application layer.
- After the fault ends, network behavior returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Application duplicate counts:** Confirm deduplication metrics catch the duplicates without amplification.
- **Throughput on the wire:** Observe inflated egress volume during the experiment.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- The traffic-shaping rule is removed at the end of `duration`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Egress only:** Operates on the egress side only.
- **TCP absorbs duplicates:** TCP-based traffic mostly absorbs duplication transparently; effects are most visible on UDP or application-layer protocols.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

CF app network duplication causes no observable effect

TCP-based traffic typically absorbs duplication transparently. To validate the fault is active, inspect outbound packet counters on the cell during the experiment; you should see roughly `packetDuplicationPercentage`% more egress packets.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [CF app network corruption](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-corruption.md): Corrupt packets to test parser robustness.
- [CF app network loss](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-loss.md): Drop packets to test retransmission and retry behavior.

| [Previous CF App Network Corruption](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-corruption.md) | [Next CF App Network Latency](../../../../resilience-testing/chaos-testing/chaos-faults/cloud-foundry/cf-app-network-latency.md) |

Last updated 12 days ago

Was this helpful?
```
apiVersion: litmuschaos.io/v1alpha1
kind: LinuxFault
metadata:
 name: cf-app-network-duplication
 labels:
  name: app-network-duplication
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
  packetDuplicationPercentage: 50
  destinationIPs: 10.0.0.42
  destinationPorts: "8125"
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

CF app network duplication duplicates `packetDuplicationPercentage` percent of egress packets from one or more instances of `app`. You can restrict the duplication to specific destination hosts, IP ranges, source ports, or destination ports. The fault lasts for `duration` seconds.

Use CF app network duplication to validate idempotency assumptions at the application layer \(HTTP requests, database writes, message-bus consumers\) and to test that the receiver's protocol layer handles duplicates correctly without amplifying the noise.

Property

Value

**Fault ID**

`cf-app-network-duplication`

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