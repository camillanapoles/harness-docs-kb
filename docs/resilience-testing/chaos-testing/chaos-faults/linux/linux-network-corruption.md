---
title: "linux-network-corruption"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-network-corruption.md
depth: 4
in_degree: 5
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **TCP recovery:** When `NETWORK_PACKET_CORRUPTION_PERCENTAGE` of egress packets are corrupted, does the application stay inside its latency SLA via TCP retransmits?
- **UDP behavior:** Do UDP-based protocols \(DNS, syslog, application metrics\) drop the corrupt packets or surface bad data?
- **Application validation:** Does the application reject malformed payloads cleanly when corruption sneaks past TCP?
- **Monitoring fidelity:** Do alerts on retransmits and connection errors fire within the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Linux chaos infrastructure installed:** The `linux-chaos-infrastructure` systemd service is `active` on the target VM and the infrastructure is in `CONNECTED` state. Go to [Linux chaos infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/linux.md) to install it.
- **Target interface exists:** Each entry in `NETWORK_INTERFACES` exists on the target VM. Confirm with `ip -br link`.
- `tc`**available:** The fault uses Linux Traffic Control \(`tc`\) with the `netem` qdisc. Provided by iproute2.

### PermissionsDirect link to heading(permissions)

The fault is classified as an **Advanced** Linux fault. The fault requires the Linux chaos infrastructure systemd service to run with the root user and root user group on the target VM so it can manage the `tc` qdisc. No cloud credentials are needed.

Go to [Linux fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/linux/permissions.md) for the combined permissions that cover every Linux fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Linux network corruption to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`DURATION`

Total duration of the fault. Accepts `[hours]h[minutes]m[seconds]s` format.

`30s`

`NETWORK_PACKET_CORRUPTION_PERCENTAGE`

Percentage of packets to corrupt \(0 to 100\).

`100`

`NETWORK_INTERFACES`

Comma-separated network interfaces to apply chaos on.

`eth0`

**Target filters \(provide at least one host or IP to limit blast radius\)**

`DESTINATION_HOSTS`

Comma-separated destination host names to target.

`""`

`DESTINATION_IPS`

Comma-separated destination IPs to target. Per-IP ports can be specified using the `ip|port` format.

`""`

`SOURCE_PORTS`

Comma-separated source ports to target. Prefix with `!` to whitelist.

`""`

`DESTINATION_PORTS`

Comma-separated destination ports to target. Prefix with `!` to whitelist.

`""`

`WHITELIST_SSH`

Keep SSH ports \(`22,2222`\) excluded from chaos.

`true`

When neither `DESTINATION_HOSTS` nor `DESTINATION_IPS` is set, the fault applies to all destinations on the interface.

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault adds a `netem` qdisc on `NETWORK_INTERFACES` that corrupts `NETWORK_PACKET_CORRUPTION_PERCENTAGE` percent of egress packets matching the configured filters for `DURATION`, then removes the qdisc.
- The configured percentage of egress packets to matched destinations is bit-flipped.
- TCP detects the corruption via checksum and retransmits; throughput drops and retransmits rise sharply.
- UDP-based protocols may receive bad data \(depending on whether the application validates payloads\).
- After the duration ends, the qdisc is removed and packet integrity returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **TCP retransmits:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `node_netstat_TcpExt_TCPLostRetransmit`.
- **Application errors:** Use a Prometheus probe on application checksum or decode error counters.
- **End-to-end availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect the active qdisc.
2. Run TCP throughput against a matched destination.
Throughput drops sharply during the chaos window and returns to baseline afterwards.
3. Inspect Linux chaos infrastructure logs.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The fault removes the `netem` qdisc when `DURATION` elapses.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also removes the qdisc.
- **Manual recovery:** If the qdisc survives an abort, remove it with `sudo tc qdisc del dev <interface> root`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Egress only:** The fault corrupts packets leaving the VM on the configured interfaces.
- **Single VM scope:** Each fault run targets one VM.
- **Corruption is random:** Bit-flips happen at random positions; payloads are usually rejected by TCP checksum, occasionally accepted as bad UDP data.
- **SSH whitelisting:** When `WHITELIST_SSH` is `false`, your SSH session may break.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux network corruption shows no measurable retransmits

Confirm the destination filter matches your test traffic. Run `tc -s qdisc show dev <interface>` to verify the `netem` qdisc is installed and check `ss -ti` for retransmit counts.

SSH session became unresponsive during the experiment

`WHITELIST_SSH` defaults to `true` to exclude ports `22` and `2222`. If your SSH session broke, your SSH may be on a different port; add it with the `!` prefix in `SOURCE_PORTS` to whitelist it.

Corruption persists after the experiment ends

If the `netem` qdisc was not removed, remove it manually with `sudo tc qdisc del dev <interface> root`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux network loss](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-loss.md): Drop packets entirely instead of corrupting them.
- [Linux network duplication](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-duplication.md): Duplicate packets instead of corrupting them.
- [Linux network latency](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-latency.md): Add latency instead of corrupting packets.

| [Previous Linux Memory Stress](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-memory-stress.md) | [Next Linux Network Duplication](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-duplication.md) |

Last updated 12 days ago

Was this helpful?
```bash
tc -s qdisc show dev <interface>
```
```bash
iperf3 -c <target> -t 30
```
```bash
sudo journalctl -u linux-chaos-infrastructure -n 100 --no-pager
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Linux network corruption flips bits in `NETWORK_PACKET_CORRUPTION_PERCENTAGE` percent of egress packets on `NETWORK_INTERFACES` of the target Linux machine for `DURATION`, then restores normal connectivity. Corruption is restricted to traffic destined for `DESTINATION_HOSTS`/`DESTINATION_IPS` and the configured port filters; SSH ports stay reachable when `WHITELIST_SSH` is `true`. The fault runs through the Linux chaos infrastructure systemd service installed on the target VM.

Use Linux network corruption to test how a workload behaves when packet payloads are damaged in transit: whether TCP retransmits keep the connection alive, whether UDP-based protocols recover, whether application checksum/verification layers reject the corrupt data, and whether monitoring detects the degradation within the alerting SLA.

Property

Value

**Fault ID**

`linux-network-corruption`

**Target**

Linux hosts

**Failure type**

Network

**Chaos infrastructure**

Linux

**Supported environments**

All

**Reversible**

Yes. The fault removes its traffic control rule when it ends.