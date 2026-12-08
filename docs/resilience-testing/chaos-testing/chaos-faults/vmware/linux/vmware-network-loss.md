---
title: "vmware-network-loss"
path: /resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-loss.md
depth: 5
in_degree: 4
out_degree: 8
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Lossy network:** When packet loss spikes, do TCP retransmits and application retries recover the request inside the SLA?
- **Heartbeat fragility:** Does cluster membership stay healthy when heartbeats lose a percentage of packets?
- **Real-time workloads:** Does media or voice quality degrade gracefully under loss?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **VMware Tools running on the guest:** Verify with `vmware-toolbox-cmd -v`.
- `tc`**installed inside the guest:** Go to for the package that provides it.
- **Sudo for**`tc`**:** `VM_USER_NAME` can run `tc qdisc` \(typically requires `sudo` or `CAP_NET_ADMIN`\).
- **vCenter chaos role:** `GOVC_USERNAME` is mapped to the chaos role per [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md).

### PermissionsDirect link to heading(permissions)

**On vCenter.** Map `GOVC_USERNAME` to the chaos role described in [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md). The role needs Guest Operations \(Program execution, Modifications, Queries\).

**On the guest OS.** `VM_USER_NAME` must be able to run `tc qdisc` on `NETWORK_INTERFACE`.

Go to [VMware fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md) for the combined permissions that cover every VMware fault.

### AuthenticationDirect link to heading(authentication)

The fault signs in to vCenter with `GOVC_USERNAME` and `GOVC_PASSWORD`, and to the guest with `VM_USER_NAME` and `VM_PASSWORD`. Go to [VMware fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/authentication.md) to store them.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

**Required**

Tunable

Description

Default

`VM_NAME`

Name of the target VM as it appears in vCenter.

`VM_USER_NAME`

OS user account on the target VM.

`VM_PASSWORD`

Password for `VM_USER_NAME`.

**Network chaos parameters**

`NETWORK_INTERFACE`

Name of the interface to apply the loss rule to \(for example `eth0`\).

`eth0`

`NETWORK_PACKET_LOSS_PERCENTAGE`

Percentage of egress packets to drop \(0-100\).

`100`

`DESTINATION_IPS`

Comma-separated list of destination IPv4/IPv6/CIDR ranges to affect. Empty means all.

`""`

`DESTINATION_HOSTS`

Comma-separated list of destination DNS names to affect. Resolved at fault start.

`""`

`SOURCE_PORTS`

Comma-separated list of source ports to filter on.

`""`

`DESTINATION_PORTS`

Comma-separated list of destination ports to filter on.

`""`

**Chaos**

`TOTAL_CHAOS_DURATION`

Total duration of the fault in seconds.

`30`

`CHAOS_INTERVAL`

Delay in seconds between iterations.

`10`

`SEQUENCE`

`parallel` or `serial`.

`parallel`

**Authentication**

`GOVC_URL`

vCenter server URL.

`""`

`GOVC_USERNAME`

vCenter user mapped to the chaos role.

`""`

`GOVC_PASSWORD`

Password for `GOVC_USERNAME`.

`""`

`GOVC_INSECURE`

Skip SSL certificate verification when set to `true`.

`true`

The fault also supports the [common tunables](../../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault authenticates to vCenter, opens a Guest Operations session on `VM_NAME` as `VM_USER_NAME`, installs a queueing discipline on `NETWORK_INTERFACE` that drops `NETWORK_PACKET_LOSS_PERCENTAGE` percent of egress packets matching the destination/port filters for `TOTAL_CHAOS_DURATION` seconds, then removes the rule.
- A configurable share of egress packets are dropped on `NETWORK_INTERFACE`.
- TCP retransmits rise; throughput drops.
- Application-layer error rates may rise; retry budgets may be consumed.
- After the duration ends, the rule is removed and loss returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **TCP retransmits:** Use a Prometheus probe on `node_netstat_Tcp_RetransSegs`.
- **Application:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert error budget is respected.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect the qdisc on the guest.
Look for a `netem` rule with `loss <percentage>%`.
2. Ping the target from outside the VM. Packet loss percentage should match `NETWORK_PACKET_LOSS_PERCENTAGE` during the window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod removes the rule.
- **Abort the experiment early:** Stopping the experiment also removes the rule.
- **Manual recovery:** `sudo tc qdisc del dev <NETWORK_INTERFACE> root`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Egress only:** The rule affects egress packets only.
- **Single interface per run:** Repeat the fault for additional interfaces.
- `tc`**required:** Without `tc` and netem, the fault cannot run.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

VMware network loss has no effect

Verify `NETWORK_INTERFACE` matches the active interface \(`ip a`\). Verify `VM_USER_NAME` can run `tc` with `sudo`. Verify `DESTINATION_IPS` or `DESTINATION_HOSTS` match the traffic you are measuring.

tc qdisc rule left behind after VMware network loss

Run `sudo tc qdisc del dev <NETWORK_INTERFACE> root` inside the guest to remove lingering rules.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [VMware network latency](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-latency.md): Add latency instead of loss.
- [VMware network rate limit](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-rate-limit.md): Cap bandwidth instead of loss.

| [Previous VMware Network Latency](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-latency.md) | [Next VMware Network Rate Limit](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-rate-limit.md) |

Last updated 12 days ago

Was this helpful?
```
sudo tc qdisc show dev eth0
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

VMware network loss drops `NETWORK_PACKET_LOSS_PERCENTAGE` percent of egress packets on the network interface `NETWORK_INTERFACE` of the Linux VM `VM_NAME` for `TOTAL_CHAOS_DURATION` seconds, then removes the loss rule. You can scope the impact to specific destinations via `DESTINATION_IPS` or `DESTINATION_HOSTS` and to specific ports via `SOURCE_PORTS`/`DESTINATION_PORTS`. The fault uses VMware Tools \(Guest Operations API\) to apply the rule inside the guest as `VM_USER_NAME`.

Use VMware network loss to test how a workload on a VMware-hosted VM behaves when packet loss spikes: whether TCP retransmits stay within the SLA, whether application-layer retries recover correctly, and whether monitoring detects the regression within the alerting SLA.

Property

Value

**Fault ID**

`vmware-network-loss`

**Target**

Linux VMs on vCenter

**Failure type**

Network

**Chaos infrastructure**

Kubernetes

**Supported environments**

Linux VMs with VMware Tools in all

**Reversible**

Yes. The fault removes its traffic control rule when it ends.