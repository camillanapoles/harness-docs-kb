---
title: "vmware-network-latency"
path: /resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-latency.md
depth: 5
in_degree: 5
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Slow downstream:** When latency to a specific dependency spikes, does the caller honor its timeout and circuit-breaker policy?
- **End-to-end SLO:** Does the end-user SLO degrade gracefully or breach when the network slows?
- **Retry storms:** Does retry logic amplify load when the dependency is slow?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Chaos infrastructure:** A Kubernetes chaos infrastructure on Kubernetes 1.21 or later. Go to [Get started](../../../../../resilience-testing/chaos-testing/get-started.md) to install one and run an experiment end to end.
- **VMware Tools running on the guest:** Verify with `vmware-toolbox-cmd -v`.
- `tc`**installed inside the guest:** Go to for the package that provides it.
- **Sudo or capability for**`tc`**:** `VM_USER_NAME` can run `tc qdisc` \(typically requires `sudo` or `CAP_NET_ADMIN`\).
- **vCenter chaos role:** `GOVC_USERNAME` is mapped to the chaos role per [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md).

### PermissionsDirect link to heading(permissions)

**On vCenter.** Map `GOVC_USERNAME` to the chaos role described in [VMware permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md). The role needs Guest Operations \(Program execution, Modifications, Queries\).

**On the guest OS.** `VM_USER_NAME` must be able to run `tc qdisc` on `NETWORK_INTERFACE`.

Go to [VMware fault permissions](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/permissions.md) for the combined permissions that cover every VMware fault.

### AuthenticationDirect link to heading(authentication)

The fault signs in to vCenter with `GOVC_USERNAME` and `GOVC_PASSWORD`, and to the guest with `VM_USER_NAME` and `VM_PASSWORD`. Go to [VMware fault authentication](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/authentication.md) to store them.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add VMware network latency to an experiment in Chaos Studio.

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

Name of the interface to apply the latency rule to \(for example `eth0`\).

`eth0`

`NETWORK_LATENCY`

Network latency to inject in milliseconds.

`2000`

`JITTER`

Jitter to add to the latency, in milliseconds.

`0`

`DESTINATION_IPS`

Comma-separated list of destination IPv4/IPv6/CIDR ranges to affect. Empty means all destinations.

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

Order in which multiple targets are stressed: `parallel` or `serial`.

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

The fault authenticates to vCenter, opens a Guest Operations session on `VM_NAME` as `VM_USER_NAME`, installs a queueing discipline on `NETWORK_INTERFACE` that delays egress packets matching `DESTINATION_IPS` / `DESTINATION_HOSTS` / `SOURCE_PORTS` / `DESTINATION_PORTS` by `NETWORK_LATENCY` ms \(\+/- `JITTER` ms\) for `TOTAL_CHAOS_DURATION` seconds, then removes the rule.
- Egress latency from `VM_NAME` to the matched destinations rises by `NETWORK_LATENCY` ms.
- Upstream callers see higher round-trip latency; SLO-sensitive paths may breach.
- After the duration ends, the `tc` rule is removed and latency returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **End-to-end latency:** Use an [HTTP probe](../../../../../resilience-testing/chaos-testing/probes/http-probe.md) from outside the VM.
- **Caller behavior:** Use a Prometheus probe on caller-side timeout and circuit-breaker metrics.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. SSH into the VM and inspect the qdisc.
You should see the `netem` rule with the configured delay during the chaos window, and it should be removed afterwards.
2. Ping the target from outside the VM. Round-trip should rise by `NETWORK_LATENCY` during the chaos window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The chaos pod removes the `tc qdisc` rule via Guest Operations.
- **Abort the experiment early:** Stopping the experiment also removes the rule.
- **Manual recovery:** SSH into the VM and run `sudo tc qdisc del dev <NETWORK_INTERFACE> root` to clear lingering rules.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Egress only:** The rule affects egress traffic from the VM. Ingress is not slowed \(peer egress is unaffected\).
- **Single interface per run:** Each fault run scopes one `NETWORK_INTERFACE`. Repeat the fault for additional interfaces.
- `tc`**required:** Without `tc` \(iproute2\) and the netem kernel module, the fault cannot run.
- **DNS at start time:** `DESTINATION_HOSTS` is resolved once at fault start. DNS changes during the chaos window are not picked up.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

VMware network latency has no effect

Verify `NETWORK_INTERFACE` matches the active interface \(run `ip a` inside the VM\). Verify `VM_USER_NAME` has `sudo` for `tc`. Verify `DESTINATION_IPS` or `DESTINATION_HOSTS` actually match the traffic you are measuring.

tc qdisc rule left behind after VMware network latency

Run `sudo tc qdisc del dev <NETWORK_INTERFACE> root` inside the guest to remove lingering rules. This can happen if VMware Tools or the chaos pod was killed mid-run.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [VMware network loss](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-loss.md): Drop packets instead of delaying them.
- [VMware network rate limit](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-rate-limit.md): Cap bandwidth instead of injecting latency.

| [Previous VMware Memory Hog](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-memory-hog.md) | [Next VMware Network Loss](../../../../../resilience-testing/chaos-testing/chaos-faults/vmware/linux/vmware-network-loss.md) |

Last updated 12 days ago

Was this helpful?
```
sudo tc qdisc show dev eth0
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

VMware network latency adds `NETWORK_LATENCY` milliseconds \(with optional `JITTER`\) of latency to egress traffic on the network interface `NETWORK_INTERFACE` of the Linux VM `VM_NAME` for `TOTAL_CHAOS_DURATION` seconds, then removes the latency rule. You can scope the impact to specific destinations via `DESTINATION_IPS` or `DESTINATION_HOSTS` and to specific ports via `SOURCE_PORTS`/`DESTINATION_PORTS`. The fault uses VMware Tools \(Guest Operations API\) to apply the rule inside the guest as `VM_USER_NAME`.

Use VMware network latency to test how a workload on a VMware-hosted VM behaves when a downstream dependency becomes slow: whether retries and timeouts work, whether circuit breakers open correctly, and whether monitoring detects the regression within the alerting SLA.

Property

Value

**Fault ID**

`vmware-network-latency`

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