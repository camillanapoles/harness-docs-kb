---
title: "linux-time-chaos"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-time-chaos.md
depth: 4
in_degree: 1
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Certificate validation:** When the clock jumps forward by `OFFSET`, do TLS certificates that just expired fail cleanly?
- **JWT/HMAC tolerance:** Are JWTs or HMAC tokens rejected for `iat`/`exp` skew, and does the application surface a clear error?
- **Scheduled jobs:** Do cron, systemd timers, or quartz schedulers double-fire \(or skip\) when time jumps?
- **Database safety:** Does the database/replication layer tolerate the time skew, or does it abort transactions with "clock went backwards" errors?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Linux chaos infrastructure installed:** The `linux-chaos-infrastructure` systemd service is `active` on the target VM and the infrastructure is in `CONNECTED` state. Go to [Linux chaos infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/linux.md) to install it.
- **NTP daemon controllable:** When `DISABLE_NTP=true`, the fault stops and restarts `systemd-timesyncd`, `chronyd`, or `ntpd`. Confirm one of these is the active time sync daemon with `timedatectl status`.

### PermissionsDirect link to heading(permissions)

The fault is classified as an **Advanced** Linux fault. The fault requires the Linux chaos infrastructure systemd service to run with the root user and root user group on the target VM so it can call `date` \(or `clock_settime`\) and manage the NTP daemon. No cloud credentials are needed.

Go to [Linux fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/linux/permissions.md) for the combined permissions that cover every Linux fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Linux time chaos to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`DURATION`

Total duration of the fault. Accepts `[hours]h[minutes]m[seconds]s` format.

`30s`

`OFFSET`

Signed time offset to apply \(for example, `+24h`, `-30m`, `+5m`\).

`+24h`

`DISABLE_NTP`

Stop the NTP daemon before applying the skew \(so NTP does not snap the clock back\) and re-enable it during revert.

`true`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

\(Optionally\) stops the NTP daemon, sets the system clock to `now + OFFSET`, holds for `DURATION`, restores the original time, and re-enables the NTP daemon.
- The system clock reports a time offset by `OFFSET` from real time for the duration of the fault.
- `date` and `timedatectl` reflect the skewed time.
- Applications that read the system clock \(TLS, JWT, scheduled jobs, distributed coordination\) see the skewed time.
- After the duration ends, the clock is set back to the \(NTP-corrected or pre-fault\) real time, and NTP resumes if it was disabled.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **System clock:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `date -u` on the target VM and assert the value is offset by `OFFSET`.
- **TLS errors:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on TLS-error counters for clients that hit certificate-expiry boundaries.
- **End-to-end availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint that depends on time \(token validation, scheduling\).
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Confirm the clock skew on the target VM.
`date` reports a time offset by `OFFSET` during the chaos window and returns to real time afterwards.
2. Confirm NTP state.
With `DISABLE_NTP=true`, NTP is inactive during the chaos window and active afterwards.
3. Inspect Linux chaos infrastructure logs.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The fault sets the clock back and re-enables NTP when `DURATION` elapses.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio triggers the same restore.
- **Manual recovery:** If the clock is left skewed, run `sudo timedatectl set-ntp true` and \(on systemd-timesyncd\) `sudo systemctl restart systemd-timesyncd` to force re-sync.
- **Workload recovery:** Applications that cached the skewed time should be restarted if they hold long-lived clock-derived state \(for example, JWT issuance windows\).
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Forward skew is more disruptive:** A negative `OFFSET` may break monotonic-clock assumptions in some libraries and is the highest-risk variant.
- **NTP daemon dependency:** If the active NTP daemon is none of `systemd-timesyncd`, `chronyd`, or `ntpd`, the `DISABLE_NTP` toggle has no effect.
- **Single VM scope:** Each fault run targets one VM.
- **Snap-back risk:** With `DISABLE_NTP=false`, NTP may correct the skew within seconds, dampening the chaos effect.
- **Subsecond precision:** `OFFSET` is applied via `date`/`clock_settime`; subsecond drift relative to other machines is not controlled.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux time chaos did not skew the clock

If `DISABLE_NTP=false`, the NTP daemon may have snapped the clock back within seconds. Set `DISABLE_NTP=true` and re-run. Confirm with `date -u` that the clock is skewed during the chaos window.

NTP did not re-enable after the experiment

The fault restarts the NTP daemon during revert. If NTP is still off, enable it manually with `sudo timedatectl set-ntp true` and `sudo systemctl start systemd-timesyncd` \(or `chronyd` or `ntpd`, whichever your distro uses\).

Application kept seeing the old time after the experiment

Some applications cache clock readings or derive deadlines from a wall clock at startup. Restart the application after the experiment to flush cached time-based state.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux service restart](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-service-restart.md): Restart the application to flush time-derived state.
- [Linux DNS spoof](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-dns-spoof.md): Redirect dependencies instead of skewing time.
- [Linux network latency](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-latency.md): Add network latency instead of skewing time.

| [Previous Linux Service Restart](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-service-restart.md) | [Next Windows](../../../../resilience-testing/chaos-testing/chaos-faults/windows.md) |

Last updated 12 days ago

Was this helpful?
```bash
date -u
timedatectl status
```
```bash
timedatectl status | grep -E "synchronized|NTP service"
sudo systemctl status systemd-timesyncd chronyd ntpd 2>/dev/null | grep Active
```
```bash
sudo journalctl -u linux-chaos-infrastructure -n 100 --no-pager
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Linux time chaos skews the system clock on the target Linux machine by `OFFSET` for `DURATION`, then restores the original time. When `DISABLE_NTP` is `true`, NTP synchronization is paused before the skew so the clock does not snap back; NTP is re-enabled during revert. The fault runs through the Linux chaos infrastructure systemd service installed on the target VM.

Use Linux time chaos to test how a workload behaves when time jumps unexpectedly: whether short-lived TLS certificates are rejected, whether HMAC/JWT validation surfaces clean errors, whether scheduled jobs misfire, whether database transactions and replication tolerate the skew, and whether monitoring detects the drift within the alerting SLA.

Property

Value

**Fault ID**

`linux-time-chaos`

**Target**

Linux hosts

**Failure type**

State

**Chaos infrastructure**

Linux

**Supported environments**

All

**Reversible**

Yes. The fault restores the clock and reenables NTP when it ends.