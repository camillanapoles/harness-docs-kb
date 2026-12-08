---
title: "linux-network-rate-limit"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-network-rate-limit.md
depth: 4
in_degree: 3
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Bandwidth headroom:** When egress is throttled to `NETWORK_BANDWIDTH`, do bulk transfers complete inside the SLA?
- **Back-pressure:** Do producers slow down cleanly when the pipe is full, or do they OOM the local buffer?
- **Queue depth:** Do queue depths in the application stay inside bounds when downstream is throttled?
- **Monitoring fidelity:** Do alerts on transmit queue length, congestion, and SLA breach fire within the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Linux chaos infrastructure installed:** The `linux-chaos-infrastructure` systemd service is `active` on the target VM and the infrastructure is in `CONNECTED` state. Go to [Linux chaos infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/linux.md) to install it.
- **Target interface exists:** Each entry in `NETWORK_INTERFACES` exists on the target VM. Confirm with `ip -br link`.
- `tc`**available:** The fault uses Linux Traffic Control \(`tc`\) with the token bucket filter \(`tbf`\) qdisc. Provided by iproute2.

### PermissionsDirect link to heading(permissions)

The fault is classified as an **Advanced** Linux fault. The fault requires the Linux chaos infrastructure systemd service to run with the root user and root user group on the target VM so it can manage the `tc` qdisc. No cloud credentials are needed.

Go to [Linux fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/linux/permissions.md) for the combined permissions that cover every Linux fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Linux network rate limit to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`DURATION`

Total duration of the fault. Accepts `[hours]h[minutes]m[seconds]s` format.

`30s`

`NETWORK_BANDWIDTH`

Bandwidth ceiling for egress traffic \(for example, `1mbit`, `512kbit`\).

`1mbit`

`BURST`

Burst size that the bucket allows above `NETWORK_BANDWIDTH` \(for example, `32kb`\).

`32kb`

`LIMIT`

Queue limit before packets start to be dropped \(for example, `2mb`\).

`2mb`

`PEAK_RATE`

Peak rate ceiling \(for example, `2mbit`\). Leave empty to skip the peak rate cap.

`""`

`MIN_BURST`

Minimum burst size, in bytes, used with `PEAK_RATE`. Leave empty to skip.

`""`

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

The fault adds a token bucket filter \(`tbf`\) qdisc on `NETWORK_INTERFACES` that caps egress bandwidth at `NETWORK_BANDWIDTH` \(with `BURST` and `LIMIT`\) for `DURATION` against the configured filters, then removes the qdisc.
- Egress throughput to matched destinations is capped at approximately `NETWORK_BANDWIDTH`.
- Burst traffic up to `BURST` is allowed; sustained traffic is throttled.
- The transmit queue grows until it hits `LIMIT`, after which packets are dropped.
- Application bulk transfers slow down; small request/response patterns may still complete inside the SLA.
- After the duration ends, the qdisc is removed and bandwidth returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Egress throughput:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `rate(node_network_transmit_bytes_total[1m])` and assert it dropped to the configured ceiling.
- **Queue depth:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `tc -s qdisc show dev <interface>` and inspect the qdisc stats.
- **End-to-end availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible bulk endpoint.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Inspect the active qdisc.
A `tbf` qdisc with the configured `rate` and `burst` should be present during the chaos window.
2. Run a bandwidth test against a matched destination.
Throughput should cap at approximately `NETWORK_BANDWIDTH` during the chaos window and return to line rate afterwards.
3. Inspect Linux chaos infrastructure logs.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The fault removes the `tbf` qdisc when `DURATION` elapses.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also removes the qdisc.
- **Manual recovery:** If the qdisc survives an abort, remove it with `sudo tc qdisc del dev <interface> root`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Egress only:** The fault throttles packets leaving the VM on the configured interfaces; ingress bandwidth is not capped.
- **Single VM scope:** Each fault run targets one VM.
- **TBF behavior:** Token bucket filtering allows short bursts above `NETWORK_BANDWIDTH`; tune `BURST` to constrain bursting.
- **SSH whitelisting:** When `WHITELIST_SSH` is `false`, your SSH session may slow down or stall if SSH ports match the filter.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux network rate limit shows no measurable throttling

Confirm the destination filter matches your test traffic. Run `tc -s qdisc show dev <interface>` to verify the `tbf` qdisc is installed. `NETWORK_BANDWIDTH` values above the line rate have no effect.

Bursts above NETWORK\_BANDWIDTH visible in monitoring

Token bucket filtering allows short bursts up to `BURST`. Reduce `BURST` \(for example, to `1kb`\) to constrain bursting. `PEAK_RATE` caps the maximum instantaneous rate when set.

Throttling persists after the experiment ends

If the `tbf` qdisc was not removed, remove it manually with `sudo tc qdisc del dev <interface> root`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux network latency](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-latency.md): Add delay instead of capping bandwidth.
- [Linux network loss](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-loss.md): Drop packets instead of throttling.
- [Linux network corruption](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-corruption.md): Corrupt packets instead of throttling.

| [Previous Linux Network Loss](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-loss.md) | [Next Linux Process Kill](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-process-kill.md) |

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

Linux network rate limit throttles egress bandwidth on `NETWORK_INTERFACES` of the target Linux machine to `NETWORK_BANDWIDTH` \(with a burst of `BURST` and queue limit `LIMIT`\) for `DURATION`, then restores normal connectivity. Rate limiting is restricted to traffic destined for `DESTINATION_HOSTS`/`DESTINATION_IPS` and the configured port filters; SSH ports stay reachable when `WHITELIST_SSH` is `true`. The fault runs through the Linux chaos infrastructure systemd service installed on the target VM.

Use Linux network rate limit to test how a workload behaves when bandwidth is constrained: whether large transfers degrade gracefully, whether back-pressure flows through the application correctly, whether buffer pools and queue depths stay inside bounds, and whether monitoring detects the saturation within the alerting SLA.

Property

Value

**Fault ID**

`linux-network-rate-limit`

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