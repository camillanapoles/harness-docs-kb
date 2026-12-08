---
title: "linux-network-loss"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-network-loss.md
depth: 4
in_degree: 9
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Packet-loss tolerance:** When `NETWORK_PACKET_LOSS_PERCENTAGE` of packets to `DESTINATION_HOSTS` are dropped, do application clients honor their own timeouts cleanly?
- **Retry storms:** Do retries amplify the lost traffic, or do exponential backoff and jitter prevent it?
- **Circuit breakers:** Does the service-mesh or application circuit breaker open within the configured threshold?
- **Monitoring fidelity:** Do alerts on connection errors, retransmits \(`node_netstat_TcpExt_TCPLostRetransmit`\), and end-to-end p99 fire within the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Linux chaos infrastructure installed:** The `linux-chaos-infrastructure` systemd service is `active` on the target VM and the infrastructure is in `CONNECTED` state. Go to [Linux chaos infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/linux.md) to install it.
- **Target interface exists:** Each entry in `NETWORK_INTERFACES` exists on the target VM. Confirm with `ip -br link`.
- `tc`**available:** The fault uses Linux Traffic Control \(`tc`\) with the `netem` qdisc to apply loss. Provided by iproute2, installed on all supported distributions.

### PermissionsDirect link to heading(permissions)

The fault is classified as an **Advanced** Linux fault. The fault requires the Linux chaos infrastructure systemd service to run with the root user and root user group on the target VM so it can manage the `tc` qdisc. No cloud credentials are needed.

Go to [Linux fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/linux/permissions.md) for the combined permissions that cover every Linux fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Linux network loss to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`DURATION`

Total duration of the fault. Accepts `[hours]h[minutes]m[seconds]s` format.

`30s`

`NETWORK_PACKET_LOSS_PERCENTAGE`

Percentage of packets to drop \(0 to 100\).

`100`

`NETWORK_INTERFACES`

Comma-separated network interfaces to apply chaos on \(for example, `eth0,ens192`\).

`eth0`

**Target filters \(provide at least one host or IP to limit blast radius\)**

`DESTINATION_HOSTS`

Comma-separated destination host names to target \(for example, `google.com,api.example.com`\).

`""`

`DESTINATION_IPS`

Comma-separated destination IPs to target. Per-IP ports can be specified using the `ip|port` format \(for example, `1.1.1.1,35.24.108.92|3000|8080`\).

`""`

`SOURCE_PORTS`

Comma-separated source ports to target. Prefix with `!` to whitelist instead of target \(for example, `!22,2222` excludes SSH\).

`""`

`DESTINATION_PORTS`

Comma-separated destination ports to target. Prefix with `!` to whitelist instead of target.

`""`

`WHITELIST_SSH`

Keep SSH ports \(`22,2222`\) excluded from chaos to preserve management access.

`true`

When neither `DESTINATION_HOSTS` nor `DESTINATION_IPS` is set, the fault applies to all destinations on the interface.

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault adds a `netem` qdisc on `NETWORK_INTERFACES` that drops `NETWORK_PACKET_LOSS_PERCENTAGE` percent of egress packets matching the configured destination and port filters for `DURATION`, then removes the qdisc.
- The configured percentage of egress packets to matched destinations is dropped for the duration of the fault.
- TCP connections see retransmissions \(`TCPLostRetransmit`\); UDP traffic loses datagrams silently.
- Application calls to the matched destinations time out or fail; retries may succeed when they hit the surviving packets.
- After the duration ends, the qdisc is removed and packet flow returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **TCP retransmits:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `node_netstat_TcpExt_TCPLostRetransmit` and assert it rose during the chaos window.
- **Application timeouts:** Use a Prometheus probe on application timeout/connection-error counters.
- **End-to-end availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint that depends on the matched destinations.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm packets were dropped and then recovered:
1. Inspect the active qdisc.
A `netem` qdisc with the configured `loss` parameter should be present during the chaos window and removed afterwards.
2. Run ping or curl against a matched destination.
Packet loss and curl timeouts should match approximately `NETWORK_PACKET_LOSS_PERCENTAGE`.
3. Inspect Linux chaos infrastructure logs.
Look for the fault start, the resolved targets, and the fault end markers.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The fault removes the `netem` qdisc when `DURATION` elapses; packets flow normally.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also removes the qdisc.
- **Manual recovery:** If the qdisc survives an abort, remove it with `sudo tc qdisc del dev <interface> root` \(or `parent ffff:` for ingress qdiscs created by the fault\).
- **Workload recovery:** Applications resume normal throughput as soon as the qdisc is removed; long-lived connections that broke must be re-established by the client.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Egress only:** The fault drops packets leaving the VM on the configured interfaces; inbound packets are not directly dropped.
- **Single VM scope:** Each fault run targets one VM \(the VM hosting the selected Linux chaos infrastructure\).
- **Loss is uniform random:** Drops are random per packet; the actual drop rate approximates `NETWORK_PACKET_LOSS_PERCENTAGE` over many packets.
- **SSH whitelisting:** When `WHITELIST_SSH` is `false`, the fault may sever your SSH session to the target VM if the SSH ports match the filter.
- **Existing qdisc:** If a custom qdisc is already attached to the interface, the fault adds a child or fails; review with `tc qdisc show` before running.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux network loss shows no packet loss

Confirm the destination filter matches your test traffic and that you are sending egress traffic on the configured `NETWORK_INTERFACES`. Run `tc -s qdisc show dev <interface>` during the chaos window to see the `netem` statistics.

SSH session dropped during the experiment

`WHITELIST_SSH` defaults to `true` to keep ports `22` and `2222` reachable. If SSH dropped, your session may be on a custom port. Add that port to `SOURCE_PORTS` with the `!` prefix to whitelist it \(for example, `!22,2222,2200`\).

Packet loss persists after the experiment ends

If the `netem` qdisc was not removed \(for example, the experiment aborted ungracefully\), remove it manually with `sudo tc qdisc del dev <interface> root`. Inspect with `tc qdisc show dev <interface>` first.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux network latency](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-latency.md): Add latency instead of dropping packets.
- [Linux network corruption](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-corruption.md): Corrupt packets instead of dropping them.
- [Linux network rate limit](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-rate-limit.md): Throttle bandwidth instead of dropping packets.

| [Previous Linux Network Latency](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-latency.md) | [Next Linux Network Rate Limit](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-rate-limit.md) |

Last updated 12 days ago

Was this helpful?
```bash
tc -s qdisc show dev <interface>
```
```bash
ping -c 20 <one-of-DESTINATION_HOSTS>
curl -w '%{http_code}\n' -m 5 https://<one-of-DESTINATION_HOSTS>
```
```bash
sudo journalctl -u linux-chaos-infrastructure -n 100 --no-pager
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Linux network loss drops `NETWORK_PACKET_LOSS_PERCENTAGE` percent of packets leaving the target Linux machine on `NETWORK_INTERFACES` for `DURATION`, then restores normal connectivity. Loss is restricted to traffic destined for `DESTINATION_HOSTS`/`DESTINATION_IPS` and the configured port filters; SSH ports stay reachable when `WHITELIST_SSH` is `true`. The fault runs through the Linux chaos infrastructure systemd service installed on the target VM.

Use Linux network loss to test how a workload behaves when the network is unreliable: whether application clients honor their own timeouts, whether retries amplify the loss, whether circuit breakers fire correctly, and whether monitoring detects the connectivity degradation within the alerting SLA.

Property

Value

**Fault ID**

`linux-network-loss`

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