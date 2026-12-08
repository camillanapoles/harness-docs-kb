---
title: "linux-network-duplication"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-network-duplication.md
depth: 4
in_degree: 2
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Idempotency:** When `NETWORK_PACKET_DUPLICATION_PERCENTAGE` of packets are duplicated, do application handlers stay idempotent \(no double-charges, no double-writes\)?
- **Queue deduplication:** Do queue consumers detect duplicate messages and discard them?
- **TCP behavior:** Do TCP sessions handle the duplicates cleanly via sequence numbers?
- **Monitoring fidelity:** Do alerts on inflated request counts or duplicate keys fire when expected?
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

Configure the following tunables when you add Linux network duplication to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`DURATION`

Total duration of the fault. Accepts `[hours]h[minutes]m[seconds]s` format.

`30s`

`NETWORK_PACKET_DUPLICATION_PERCENTAGE`

Percentage of packets to duplicate \(0 to 100\).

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

The fault adds a `netem` qdisc on `NETWORK_INTERFACES` that duplicates `NETWORK_PACKET_DUPLICATION_PERCENTAGE` percent of egress packets matching the configured filters for `DURATION`, then removes the qdisc.
- The configured percentage of egress packets to matched destinations is duplicated on the wire.
- TCP collapses duplicates via sequence numbers; the application sees one copy per logical message.
- UDP-based protocols deliver duplicates to the application; if the application is not idempotent, side effects fire twice.
- After the duration ends, the qdisc is removed and packet delivery returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Inflated egress counters:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `node_network_transmit_packets_total` and assert it rose.
- **Duplicate detection:** Use a Prometheus probe on application-level "duplicate detected" counters if available.
- **End-to-end correctness:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) to assert no double-writes occurred in the database.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect the active qdisc.
2. Capture traffic on the interface and confirm duplicates.
Duplicate sequence numbers or repeated UDP datagrams should be visible during the chaos window.
3. Inspect Linux chaos infrastructure logs.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The fault removes the `netem` qdisc when `DURATION` elapses.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also removes the qdisc.
- **Manual recovery:** If the qdisc survives an abort, remove it with `sudo tc qdisc del dev <interface> root`.
- **Workload recovery:** If duplicate messages caused state divergence \(double-writes, double-charges\), reconcile the data using application-level cleanup.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Egress only:** The fault duplicates packets leaving the VM on the configured interfaces.
- **Single VM scope:** Each fault run targets one VM.
- **TCP collapses duplicates:** TCP-based applications usually see one logical message regardless; the failure surface is on UDP and on raw counters.
- **SSH whitelisting:** When `WHITELIST_SSH` is `false`, SSH session control messages may be duplicated and disrupt the terminal.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux network duplication shows no measurable duplicates

Confirm the destination filter matches your test traffic. Run `tcpdump` on the interface to see duplicate packets directly. TCP applications hide duplicates; assert on raw egress counters or use a UDP-based test.

SSH session behaving oddly during the experiment

`WHITELIST_SSH` defaults to `true` to exclude ports `22` and `2222`. If your SSH session is disrupted, your SSH may be on a different port; add it with the `!` prefix in `SOURCE_PORTS` to whitelist it.

Duplicates persist after the experiment ends

If the `netem` qdisc was not removed, remove it manually with `sudo tc qdisc del dev <interface> root`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux network loss](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-loss.md): Drop packets instead of duplicating them.
- [Linux network corruption](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-corruption.md): Corrupt packets instead of duplicating them.
- [Linux network latency](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-latency.md): Add latency instead of duplicating packets.

| [Previous Linux Network Corruption](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-corruption.md) | [Next Linux Network Latency](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-latency.md) |

Last updated 12 days ago

Was this helpful?
```bash
tc -s qdisc show dev <interface>
```
```bash
sudo tcpdump -i <interface> -c 100 host <target>
```
```bash
sudo journalctl -u linux-chaos-infrastructure -n 100 --no-pager
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Linux network duplication duplicates `NETWORK_PACKET_DUPLICATION_PERCENTAGE` percent of egress packets on `NETWORK_INTERFACES` of the target Linux machine for `DURATION`, then restores normal connectivity. Duplication is restricted to traffic destined for `DESTINATION_HOSTS`/`DESTINATION_IPS` and the configured port filters; SSH ports stay reachable when `WHITELIST_SSH` is `true`. The fault runs through the Linux chaos infrastructure systemd service installed on the target VM.

Use Linux network duplication to test how a workload behaves when packets arrive twice: whether the application is idempotent under at-least-once delivery, whether duplicate detection works in queues, and whether monitoring distinguishes duplication from new traffic.

Property

Value

**Fault ID**

`linux-network-duplication`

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