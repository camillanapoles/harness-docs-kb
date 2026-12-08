---
title: "linux-network-latency"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-network-latency.md
depth: 4
in_degree: 6
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Latency tolerance:** When traffic to `DESTINATION_HOSTS` is delayed by `NETWORK_LATENCY` milliseconds, does the application stay inside its p95/p99 SLA?
- **Timeout behavior:** Do client timeouts fire cleanly, or do connections pile up and exhaust thread pools?
- **Retry storms:** Do retries amplify the slow traffic, or do exponential backoff and jitter contain it?
- **Monitoring fidelity:** Do alerts on end-to-end latency, queue depth, and timeout counters fire within the alerting SLA?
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

Configure the following tunables when you add Linux network latency to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`DURATION`

Total duration of the fault. Accepts `[hours]h[minutes]m[seconds]s` format.

`30s`

`NETWORK_LATENCY`

Latency to inject in milliseconds.

`2000`

`JITTER`

Additional jitter \(variance\) to apply with `NETWORK_LATENCY`, in milliseconds.

`0`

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

Comma-separated source ports to target. Prefix with `!` to whitelist instead of target.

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

The fault adds a `netem` qdisc on `NETWORK_INTERFACES` that delays egress packets matching the configured destination and port filters by `NETWORK_LATENCY` \(with optional `JITTER`\) for `DURATION`, then removes the qdisc.
- Round-trip time to matched destinations rises by approximately `NETWORK_LATENCY` \(with `+/- JITTER` variance\).
- Application calls take longer; tail latency \(`p99`\) is most affected.
- Time-sensitive protocols \(synchronous RPC, database keep-alives\) may exceed their timeouts.
- After the duration ends, the qdisc is removed and packet delay returns to baseline.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Network RTT:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `ping -c 5 <target>` and assert the RTT rose by `NETWORK_LATENCY`.
- **Application latency:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on application p95/p99 metrics.
- **End-to-end availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm latency was added and then removed:
1. Inspect the active qdisc.
A `netem` qdisc with the configured `delay` should be present during the chaos window and removed afterwards.
2. Run ping against a matched destination.
RTT should rise by approximately `NETWORK_LATENCY` \(with `+/- JITTER` variance\) during the chaos window.
3. Inspect Linux chaos infrastructure logs.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The fault removes the `netem` qdisc when `DURATION` elapses.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also removes the qdisc.
- **Manual recovery:** If the qdisc survives an abort, remove it with `sudo tc qdisc del dev <interface> root`.
- **Workload recovery:** Applications resume normal latency on the next send.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Egress only:** The fault delays packets leaving the VM on the configured interfaces; inbound packets are not delayed.
- **Single VM scope:** Each fault run targets one VM.
- **Delay variance:** With `JITTER` set, delay is randomized within `+/- JITTER` of `NETWORK_LATENCY`; the actual distribution approximates a uniform random over many packets.
- **SSH whitelisting:** When `WHITELIST_SSH` is `false`, your SSH session may stall if SSH ports match the filter.
- **Existing qdisc:** If a custom qdisc is already attached, the fault may fail; review with `tc qdisc show` before running.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux network latency shows no measurable RTT increase

Confirm the destination filter matches your test traffic. Run `tc -s qdisc show dev <interface>` to verify the `netem` qdisc is installed. `NETWORK_LATENCY` values below the baseline RTT may not be observable.

SSH session became slow during the experiment

`WHITELIST_SSH` defaults to `true` to exclude ports `22` and `2222`. If your SSH session became slow, your SSH may be on a different port; add it with the `!` prefix in `SOURCE_PORTS` to whitelist it.

Latency persists after the experiment ends

If the `netem` qdisc was not removed, remove it manually with `sudo tc qdisc del dev <interface> root`. Inspect with `tc qdisc show dev <interface>` first.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux network loss](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-loss.md): Drop packets instead of delaying them.
- [Linux network corruption](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-corruption.md): Corrupt packets instead of delaying them.
- [Linux network rate limit](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-rate-limit.md): Throttle bandwidth instead of adding delay.

| [Previous Linux Network Duplication](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-duplication.md) | [Next Linux Network Loss](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-loss.md) |

Last updated 12 days ago

Was this helpful?
```bash
tc -s qdisc show dev <interface>
```
```bash
ping -c 10 <one-of-DESTINATION_HOSTS>
```
```bash
sudo journalctl -u linux-chaos-infrastructure -n 100 --no-pager
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Linux network latency adds `NETWORK_LATENCY` milliseconds of delay \(plus optional `JITTER`\) to packets leaving the target Linux machine on `NETWORK_INTERFACES` for `DURATION`, then restores normal connectivity. Delay is restricted to traffic destined for `DESTINATION_HOSTS`/`DESTINATION_IPS` and the configured port filters; SSH ports stay reachable when `WHITELIST_SSH` is `true`. The fault runs through the Linux chaos infrastructure systemd service installed on the target VM.

Use Linux network latency to test how a workload behaves when the network is slow: whether application timeouts fire cleanly, whether retries amplify the delay, whether tail latency exceeds the SLA, and whether monitoring detects the degradation within the alerting SLA.

Property

Value

**Fault ID**

`linux-network-latency`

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