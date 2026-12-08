---
title: "windows-network-corruption"
path: /resilience-testing/chaos-testing/chaos-faults/windows/windows-network-corruption.md
depth: 4
in_degree: 2
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Corrupted packets on the wire:** When packet payloads are corrupted, does TCP detect the corruption and retransmit?
- **UDP workloads:** Does the application detect and recover from corrupted UDP packets?
- **Cluster heartbeat fragility:** Does cluster membership stay healthy when heartbeat packets are corrupted?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Windows chaos infrastructure:** The `WindowsChaosInfrastructure` service is running on the target VM and the infrastructure shows as **Connected** in Harness. Go to [Windows infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/windows.md) to install it.
- **Administrator privileges:** Network corruption is an Advanced fault and requires the Windows chaos infrastructure to run as administrator.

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

`NETWORK_PACKET_CORRUPTION_PERCENTAGE`

Percentage of egress packets to corrupt \(0-100\).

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

Hostnames excluded from corruption.

`""`

`NETWORK_WHITELIST_DESTINATION_IPS`

IPs/CIDRs excluded from corruption.

`""`

`NETWORK_WHITELIST_DESTINATION_PORTS`

Ports excluded from corruption.

`""`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The Windows chaos infrastructure on the target VM installs a network filter that corrupts `NETWORK_PACKET_CORRUPTION_PERCENTAGE` percent of egress packets matching the destination/port/protocol filters \(minus the whitelist\) for `DURATION`, then removes the filter.
- A configurable share of egress packets have their payload corrupted.
- TCP receivers detect bad checksums and discard the packets; retransmits follow.
- UDP receivers either drop or process garbled payloads depending on the workload's checksum behavior.
- After the duration ends, the filter is removed and traffic returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **TCP retransmits:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on Windows Exporter `windows_net_*` TCP retransmit counters.
- **Workload:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) and assert error budget is respected.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. From a peer machine, observe TCP retransmits to the target VM during the chaos window.
2. Run a quick HTTP transfer from the VM. Throughput should drop because of retransmits.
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
- **TCP often masks corruption:** TCP receivers discard corrupted packets and trigger retransmits, so the visible effect is throughput loss, not data corruption at the app layer.
- **Administrator required:** This is an Advanced fault and requires the Windows chaos infrastructure to run as administrator.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Windows network corruption has no observable effect

TCP recovers from corruption with retransmits, so the most visible signal is throughput drop. Verify with packet capture that retransmits are happening. For UDP workloads, the workload itself must detect and handle the corruption.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Windows network latency](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-network-latency.md): Add latency instead of corrupting packets.
- [Windows network loss](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-network-loss.md): Drop packets instead of corrupting them.

| [Previous Windows Memory Stress](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-memory-stress.md) | [Next Windows Network Duplication](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-network-duplication.md) |

Last updated 12 days ago

Was this helpful?
```bash
tcpdump host <vm-ip> | grep retransmission
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Windows network corruption corrupts `NETWORK_PACKET_CORRUPTION_PERCENTAGE` percent of egress packets from the target Windows VM to destinations listed in `DESTINATION_HOSTS`/`DESTINATION_IPS` on ports `DESTINATION_PORTS` and protocols `NETWORK_PROTOCOLS` for `DURATION`, then removes the filter. The fault runs through the Windows chaos infrastructure service on the target VM. Use the `NETWORK_WHITELIST_*` tunables to spare specific destinations.

Use Windows network corruption to test how a workload on a Windows VM behaves when packets are corrupted: whether TCP checksums catch the corruption, whether application retries recover, whether monitoring detects the regression within the alerting SLA, and whether on-call alerts fire correctly.

Property

Value

**Fault ID**

`windows-network-corruption`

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