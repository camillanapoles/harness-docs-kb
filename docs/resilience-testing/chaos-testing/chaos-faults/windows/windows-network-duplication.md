---
title: "windows-network-duplication"
path: /resilience-testing/chaos-testing/chaos-faults/windows/windows-network-duplication.md
depth: 4
in_degree: 2
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Duplicate packets on the wire:** Does TCP de-duplicate correctly, or does the workload's TCP stack misbehave?
- **UDP idempotency:** Do UDP receivers handle duplicates correctly, or does the workload process the same event twice?
- **Bandwidth spike:** Does the bandwidth spike trigger alerts and/or violate rate limits?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Windows chaos infrastructure:** The `WindowsChaosInfrastructure` service is running on the target VM and the infrastructure shows as **Connected** in Harness. Go to [Windows infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/windows.md) to install it.
- **Administrator privileges:** Network duplication is an Advanced fault and requires the Windows chaos infrastructure to run as administrator.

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

`NETWORK_PACKET_DUPLICATION_PERCENTAGE`

Percentage of egress packets to duplicate \(0-100\).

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

Hostnames excluded from duplication.

`""`

`NETWORK_WHITELIST_DESTINATION_IPS`

IPs/CIDRs excluded from duplication.

`""`

`NETWORK_WHITELIST_DESTINATION_PORTS`

Ports excluded from duplication.

`""`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The Windows chaos infrastructure on the target VM installs a network filter that duplicates `NETWORK_PACKET_DUPLICATION_PERCENTAGE` percent of egress packets matching the destination/port/protocol filters \(minus the whitelist\) for `DURATION`, then removes the filter.
- A configurable share of egress packets are sent twice.
- TCP receivers de-duplicate; UDP receivers see duplicates.
- Egress bandwidth approximately doubles for affected flows.
- After the duration ends, the filter is removed and traffic returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Egress bandwidth:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on Windows Exporter network counters.
- **Workload:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md).
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect egress bytes on the VM during the chaos window.
Bytes sent per second should rise during the window.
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
- **TCP often masks duplication:** TCP receivers de-duplicate, so the visible effect is bandwidth doubling, not duplicate processing at the app layer.
- **Administrator required:** This is an Advanced fault and requires the Windows chaos infrastructure to run as administrator.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Windows network duplication has no observable effect

TCP de-duplicates transparently, so the most visible signal is egress-bandwidth doubling. For UDP workloads, the workload must check for duplicate messages itself.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Windows network loss](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-network-loss.md): Drop packets instead of duplicating them.
- [Windows network corruption](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-network-corruption.md): Corrupt packets instead of duplicating them.

| [Previous Windows Network Corruption](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-network-corruption.md) | [Next Windows Network Latency](../../../../resilience-testing/chaos-testing/chaos-faults/windows/windows-network-latency.md) |

Last updated 12 days ago

Was this helpful?
```bash
Get-Counter '\Network Interface(*)\Bytes Sent/sec' -Continuous
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Windows network duplication duplicates `NETWORK_PACKET_DUPLICATION_PERCENTAGE` percent of egress packets from the target Windows VM to destinations listed in `DESTINATION_HOSTS`/`DESTINATION_IPS` on ports `DESTINATION_PORTS` and protocols `NETWORK_PROTOCOLS` for `DURATION`, then removes the filter. The fault runs through the Windows chaos infrastructure service on the target VM. Use the `NETWORK_WHITELIST_*` tunables to spare specific destinations.

Use Windows network duplication to test how a workload on a Windows VM behaves when packets are duplicated: whether TCP de-duplication handles the load, whether UDP receivers handle duplicate packets at the application layer, whether monitoring detects bandwidth spikes, and whether on-call alerts fire correctly.

Property

Value

**Fault ID**

`windows-network-duplication`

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