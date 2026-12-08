---
title: "vmware-network-rate-limit"
path: /resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-rate-limit.md
depth: 5
in_degree: 4
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Constrained bandwidth:** When bandwidth is throttled, does the workload degrade inside the SLA?
- **Replication backlog:** Does database replication catch up after the cap is removed?
- **Backup window:** Does a backup job complete within the maintenance window when bandwidth halves?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **VMware Tools** running on the guest.
- `tc`**installed inside the guest:** Go to for the package that provides it.
- **Sudo for**`tc`**:** `VM_USER_NAME` can run `tc qdisc` on `NETWORK_INTERFACE`.
- **vCenter chaos role:** per [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md).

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

**Rate-limit parameters**

`NETWORK_INTERFACE`

Name of the interface to throttle.

`eth0`

`NETWORK_BANDWIDTH`

Bandwidth cap with unit \(for example `1mbit`, `512kbit`\).

`1mbit`

`BURST`

Maximum burst size with unit \(for example `2kb`\).

`""`

`LIMIT`

Queue limit in bytes \(for example `20mb`\).

`""`

`PEAK_RATE`

Peak rate for the bucket \(for example `1mb`\).

`""`

`MIN_BURST`

Minimum chunk size with unit \(for example `1540`\).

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

The fault authenticates to vCenter, opens a Guest Operations session on `VM_NAME` as `VM_USER_NAME`, installs a token-bucket queueing discipline on `NETWORK_INTERFACE` that caps egress bandwidth at `NETWORK_BANDWIDTH` \(with `BURST`, `LIMIT`, `PEAK_RATE`, `MIN_BURST` when set\) for `TOTAL_CHAOS_DURATION` seconds, then removes the rule.
- Egress throughput from `VM_NAME` is capped at `NETWORK_BANDWIDTH`.
- Large transfers slow down; replication may fall behind.
- After the duration ends, the cap is removed and throughput returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Throughput:** Use a Prometheus probe on `node_network_transmit_bytes_total`.
- **Replication lag:** Use a [command probe](../../../../../resilience-testing/chaos-testing/probes/command-probe.md) that reads the replication lag from your database.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect the qdisc on the guest.
Look for the token-bucket filter with the configured rate.
2. Run an iperf/scp transfer from the VM. Throughput should be capped at `NETWORK_BANDWIDTH` during the window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod removes the rule.
- **Abort the experiment early:** Stopping the experiment also removes the rule.
- **Manual recovery:** `sudo tc qdisc del dev <NETWORK_INTERFACE> root`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Egress only:** The cap applies to egress traffic only.
- **Single interface per run:** Repeat the fault for additional interfaces.
- **Unit format:** `NETWORK_BANDWIDTH` must include a `tc`-compatible unit \(`kbit`, `mbit`, etc\).
* * *

## TroubleshootingDirect link to heading(troubleshooting)

VMware network rate limit has no observable effect

Verify `NETWORK_INTERFACE` matches the active interface inside the guest \(`ip a`\). Verify the workload actually transmits more than `NETWORK_BANDWIDTH` before the cap. Verify `VM_USER_NAME` can run `tc` with `sudo`.

tc rule remains after VMware network rate limit ends

Run `sudo tc qdisc del dev <NETWORK_INTERFACE> root` inside the guest to remove lingering rules.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [VMware network latency](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-latency.md): Add latency instead of throttling bandwidth.
- [VMware network loss](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-loss.md): Drop packets instead of throttling.

| [Previous VMware Network Loss](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-loss.md) | [Next VMware Process Kill](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-process-kill.md) |

Last updated 12 days ago

Was this helpful?
```
sudo tc qdisc show dev eth0
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

VMware network rate limit caps egress bandwidth on the network interface `NETWORK_INTERFACE` of the Linux VM `VM_NAME` to `NETWORK_BANDWIDTH` \(with optional `BURST` and `LIMIT`\) for `TOTAL_CHAOS_DURATION` seconds, then removes the cap. The fault uses VMware Tools \(Guest Operations API\) to apply the rule inside the guest as `VM_USER_NAME`.

Use VMware network rate limit to test how a workload on a VMware-hosted VM behaves when bandwidth is constrained: whether streaming/transfer workloads degrade gracefully, whether retries amplify the slowdown, and whether monitoring detects the regression within the alerting SLA.

Property

Value

**Fault ID**

`vmware-network-rate-limit`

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