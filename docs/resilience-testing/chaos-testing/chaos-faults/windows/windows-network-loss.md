---
title: "windows-network-loss"
path: /resilience-testing/chaos-testing/chaos-faults/windows/windows-network-loss.md
depth: 4
in_degree: 5
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Lossy network:** When packet loss spikes, do TCP retransmits and application retries recover the request inside the SLA?
- **Cluster membership:** Does Windows Failover Cluster stay healthy when heartbeats lose a percentage of packets?
- **Real-time workloads:** Does media or voice quality degrade gracefully under loss?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Windows chaos infrastructure:** The `WindowsChaosInfrastructure` service is running on the target VM and the infrastructure shows as **Connected** in Harness. Go to [Windows infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/windows.md) to install it.
- **Administrator privileges:** Network loss is an Advanced fault and requires the Windows chaos infrastructure to run as administrator.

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

`NETWORK_PACKET_LOSS_PERCENTAGE`

Percentage of egress packets to drop \(0-100\).

`100`

`DESTINATION_HOSTS`

Comma-separated destination hostnames.

`""`

`DESTINATION_IPS`

Comma-separated destination IPs/CIDRs.

`""`

`DESTINATION_PORTS`

Comma-separated destination ports.

`""`

`NETWORK_PROTOCOLS`

Comma-separated protocols \(`tcp`, `udp`, `icmp`\).

`""`

`NETWORK_WHITELIST_DESTINATION_HOSTS`

Hostnames excluded from loss.

`""`

`NETWORK_WHITELIST_DESTINATION_IPS`

IPs/CIDRs excluded from loss.

`""`

`NETWORK_WHITELIST_DESTINATION_PORTS`

Ports excluded from loss.

`""`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The Windows chaos infrastructure on the target VM installs a network filter that drops `NETWORK_PACKET_LOSS_PERCENTAGE` percent of egress packets matching the destination/port/protocol filters \(minus the whitelist\) for `DURATION`, then removes the filter.
- A configurable share of egress packets are dropped.
- TCP retransmits rise; throughput drops.
- Application-layer error rates may rise; retry budgets may be consumed.
- After the duration ends, the filter is removed and packet loss returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Connectivity:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `Test-NetConnection <host> -InformationLevel Detailed`.
- **Workload:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert error budget is respected.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Ping a target host from the VM during the chaos window.
Loss percentage should match `NETWORK_PACKET_LOSS_PERCENTAGE`.
2. Run a quick HTTP call from a peer machine. Error rate should reflect the loss.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The Windows chaos infrastructure removes the filter.
- **Abort the experiment early:** Stopping the experiment also removes the filter.
- **Manual recovery:** Restart the Windows chaos infrastructure service if filters survive.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Egress only:** The rule affects egress packets only.
- **Administrator required:** This is an Advanced fault and requires the Windows chaos infrastructure to run as administrator.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Windows network loss has no observable effect

Verify `DESTINATION_HOSTS` or `DESTINATION_IPS` match the traffic you are measuring. Confirm the Windows chaos infrastructure is running as administrator. If the workload uses a proxy or VPN, the rule may not match the real egress path.

Windows network loss fails with access denied

The Windows chaos infrastructure must run as administrator to install network filters. Reinstall the infrastructure as administrator and retry. Go to [Windows fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/windows/permissions.md) to check which faults need an administrator.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Windows network latency](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-network-latency.md): Add latency instead of dropping packets.
- [Windows blackhole chaos](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-blackhole-chaos.md): Block traffic entirely instead of dropping a percentage.

| [Previous Windows Network Latency](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-network-latency.md) | [Next Windows Process Kill](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-process-kill.md) |

Last updated 12 days ago

Was this helpful?
```bash
ping <DESTINATION_HOSTS_entry> -n 100
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Windows network loss drops `NETWORK_PACKET_LOSS_PERCENTAGE` percent of egress packets from the target Windows VM to destinations listed in `DESTINATION_HOSTS`/`DESTINATION_IPS` on ports `DESTINATION_PORTS` and protocols `NETWORK_PROTOCOLS` for `DURATION`, then removes the filter. The fault runs through the Windows chaos infrastructure service on the target VM. Use the `NETWORK_WHITELIST_*` tunables to spare specific destinations from the loss.

Use Windows network loss to test how a workload on a Windows VM behaves when packet loss spikes: whether TCP retransmits stay within the SLA, whether application-layer retries recover correctly, and whether monitoring detects the regression within the alerting SLA.

Property

Value

**Fault ID**

`windows-network-loss`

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