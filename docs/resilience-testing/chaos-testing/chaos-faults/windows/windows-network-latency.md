---
title: "windows-network-latency"
path: /resilience-testing/chaos-testing/chaos-faults/windows/windows-network-latency.md
depth: 4
in_degree: 4
out_degree: 8
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Slow dependency:** When latency to a specific dependency spikes, does the caller honour its timeout and circuit-breaker policy?
- **End-to-end SLO:** Does the end-user SLO degrade gracefully?
- **Retry storms:** Does retry logic amplify load when the dependency is slow?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Windows chaos infrastructure:** The `WindowsChaosInfrastructure` service is running on the target VM and the infrastructure shows as **Connected** in Harness. Go to [Windows infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/windows.md) to install it.
- **Administrator privileges:** Network latency is an Advanced fault and requires the Windows chaos infrastructure to run as administrator.

### PermissionsDirect link to heading(permissions)

The fault is classified as **Advanced** and requires the Windows chaos infrastructure to run as administrator on the target VM.

Go to [Windows fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/windows/permissions.md) for the combined permissions that cover every Windows fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

**Chaos**

Tunable

Description

Default

`DURATION`

Total duration of the fault as a Go duration string \(for example `30s`\).

`30s`

`NETWORK_LATENCY`

Latency to inject in milliseconds.

`2000`

`NETWORK_JITTER`

Random jitter added on top of the latency, in milliseconds.

`0`

`DESTINATION_HOSTS`

Comma-separated destination hostnames to slow.

`""`

`DESTINATION_IPS`

Comma-separated destination IPs/CIDRs to slow.

`""`

`DESTINATION_PORTS`

Comma-separated destination ports to filter on.

`""`

`NETWORK_PROTOCOLS`

Comma-separated protocols \(`tcp`, `udp`, `icmp`\).

`""`

`NETWORK_WHITELIST_DESTINATION_HOSTS`

Hostnames excluded from latency.

`""`

`NETWORK_WHITELIST_DESTINATION_IPS`

IPs/CIDRs excluded from latency.

`""`

`NETWORK_WHITELIST_DESTINATION_PORTS`

Ports excluded from latency.

`""`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The Windows chaos infrastructure on the target VM installs a network filter that adds `NETWORK_LATENCY` ms \(\+/- `NETWORK_JITTER` ms\) to egress traffic matching `DESTINATION_HOSTS`/`DESTINATION_IPS`, `DESTINATION_PORTS`, and `NETWORK_PROTOCOLS` \(minus the whitelist\) for `DURATION`, then removes the filter.
- Egress latency from the VM to matched destinations rises by `NETWORK_LATENCY` ms.
- Upstream callers see higher round-trip latency.
- After the duration ends, the filter is removed and latency returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **End-to-end latency:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) from outside the VM.
- **Caller behavior:** Use a Prometheus probe on caller-side timeout and circuit-breaker metrics.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Run `Test-NetConnection <DESTINATION_HOSTS_entry> -InformationLevel Detailed` from the target VM. `PingReplyDetails.RoundtripTime` should rise by `NETWORK_LATENCY` during the chaos window.
2. Run a quick HTTP call from a peer machine. Round-trip should rise during the window.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The Windows chaos infrastructure removes the filter.
- **Abort the experiment early:** Stopping the experiment also removes the filter.
- **Manual recovery:** Restart the Windows chaos infrastructure service \(`Restart-Service WindowsChaosInfrastructure`\) if filters survive.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Egress only:** The rule affects egress traffic from the VM. Ingress is not slowed.
- **DNS at start:** `DESTINATION_HOSTS` is resolved when the rule is installed.
- **Administrator required:** This is an Advanced fault and requires the Windows chaos infrastructure to run as administrator.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Windows network latency has no observable effect

Verify `DESTINATION_HOSTS` or `DESTINATION_IPS` actually match the traffic you are measuring. If the workload uses a proxy or VPN, the rule may not match the real egress path.

Windows network latency fails with access denied

The Windows chaos infrastructure must run as administrator to install network filters. Reinstall the infrastructure as administrator and retry. Go to [Windows fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/windows/permissions.md) to check which faults need an administrator.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Windows network loss](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-network-loss.md): Drop packets instead of delaying them.
- [Windows blackhole chaos](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-blackhole-chaos.md): Block traffic entirely instead of slowing it.

| [Previous Windows Network Duplication](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-network-duplication.md) | [Next Windows Network Loss](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-network-loss.md) |

Last updated 12 days ago

Was this helpful?

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Windows network latency adds `NETWORK_LATENCY` milliseconds \(with optional `NETWORK_JITTER`\) of latency to egress traffic from the target Windows VM to the destinations listed in `DESTINATION_HOSTS`/`DESTINATION_IPS` on ports `DESTINATION_PORTS` and protocols `NETWORK_PROTOCOLS` for `DURATION`, then removes the rule. The fault runs through the Windows chaos infrastructure service on the target VM. Use the `NETWORK_WHITELIST_*` tunables to spare specific destinations from the latency.

Use Windows network latency to test how a workload on a Windows VM behaves when a downstream dependency becomes slow: whether retries and timeouts work, whether circuit breakers open correctly, and whether monitoring detects the regression within the alerting SLA.

Property

Value

**Fault ID**

`windows-network-latency`

**Target**

Windows VMs

**Failure type**

Network

**Chaos infrastructure**

Windows

**Supported environments**

All

**Reversible**

Yes. The fault removes its network filter when it ends.