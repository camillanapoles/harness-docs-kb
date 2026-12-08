---
title: "linux-dns-error"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-dns-error.md
depth: 4
in_degree: 2
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **DNS failure paths:** When `HOST_NAMES` fail to resolve, do application clients surface clean errors or hang on the resolver?
- **Cache absorption:** Do local DNS caches \(nscd, systemd-resolved\) absorb the failure for previously resolved entries?
- **Retry storms:** Do dependent services retry the failed lookups in a way that amplifies the outage?
- **Monitoring fidelity:** Do alerts on DNS failures, connection errors, and end-to-end p99 fire within the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Linux chaos infrastructure installed:** The `linux-chaos-infrastructure` systemd service is `active` on the target VM and the infrastructure is in `CONNECTED` state. Go to [Linux chaos infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/linux.md) to install it.
- **DNS interceptor port available:** `DNS_PORT` \(default `53`\) is not bound by another resolver on the target VM, or the fault is configured to coexist with a local resolver.
- `/tmp`**is exec-mountable:** The DNS interceptor binary executes from `/tmp`. Verify with `findmnt -l | grep noexec | grep /tmp`. If `/tmp` is mounted `noexec`, remount with `sudo mount /tmp -o remount,exec`.

### PermissionsDirect link to heading(permissions)

The fault is classified as an **Advanced** Linux fault. The fault requires the Linux chaos infrastructure systemd service to run with the root user and root user group on the target VM so it can bind the DNS interceptor port and rewrite resolution. No cloud credentials are needed.

Go to [Linux fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/linux/permissions.md) for the combined permissions that cover every Linux fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Linux DNS error to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`DURATION`

Total duration of the fault. Accepts `[hours]h[minutes]m[seconds]s` format \(for example, `30s`, `1m25s`, `1h3m2s`\).

`30s`

`HOST_NAMES`

Comma-separated host names to fail. Leave empty to fail every query forwarded to the interceptor.

`""`

`MATCH_SCHEME`

Match type for host names. Accepts `exact` or `substring`.

`exact`

`UPSTREAM_SERVER`

Upstream DNS server used for forwarding queries that do not match `HOST_NAMES`. Leave empty to use the system resolver.

`""`

`DNS_PORT`

Port on which the DNS interceptor listens for redirected queries.

`53`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault redirects DNS traffic on the target VM to a local interceptor on `DNS_PORT` for `DURATION`. Queries matching `HOST_NAMES` per `MATCH_SCHEME` are answered with a failure; other queries are forwarded to `UPSTREAM_SERVER` \(or the system resolver\).
- Lookups for `HOST_NAMES` return a failure \(`SERVFAIL` or equivalent\) for the duration of the fault.
- Application clients see DNS errors when they attempt to resolve the matched hosts; subsequent TCP/HTTP calls fail with `nodename nor servname provided`-style errors.
- Lookups for hosts that do not match continue to succeed via `UPSTREAM_SERVER`.
- After the duration ends, DNS redirection is removed and normal resolution resumes.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **DNS failures:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `dig @127.0.0.1 -p <DNS_PORT> <host>` and assert it returns `SERVFAIL` during the chaos window.
- **Application errors:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on application DNS or connection-error metrics.
- **End-to-end availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint that depends on the matched hosts.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm DNS was failing and then recovered:
1. Query a matched host.
The query should return `SERVFAIL` \(or empty `getent`\) during the chaos window and resolve normally afterwards.
2. Query a non-matched host.
The query should resolve normally throughout, confirming the filter is working.
3. Inspect Linux chaos infrastructure logs.
Look for the fault start, the redirect setup, and the fault end markers.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The fault removes the DNS redirect and stops the interceptor when `DURATION` elapses.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also removes the redirect.
- **Manual recovery:** If the redirect survives an abort, flush iptables rules created by the fault \(`sudo iptables -t nat -L -n -v` to inspect\) and kill the interceptor with `sudo pkill -f <interceptor-binary>` \(the binary name is recorded in the Linux chaos infrastructure logs\).
- **Cache purge:** Flush local DNS caches with `sudo systemd-resolve --flush-caches` or `sudo nscd -i hosts` if cached failures persist after the chaos window.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Single VM scope:** Each fault run targets one VM \(the VM hosting the selected Linux chaos infrastructure\).
- **System resolver coexistence:** If a local resolver \(systemd-resolved, dnsmasq\) already binds port `53`, configure `DNS_PORT` to a free port and verify clients use it.
- **TTL-bound cache:** Previously resolved hosts may continue to resolve from `nscd` or `systemd-resolved` cache until the TTL expires.
- **No partial failure mode:** Matched lookups always fail; there is no failure rate tunable. Use a smaller `HOST_NAMES` set to limit blast radius.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux DNS error does not cause resolution failures

Confirm clients are using the interceptor port \(`DNS_PORT`\) and that `nscd` or `systemd-resolved` is not serving cached answers. Flush local DNS caches and re-test. Also verify the `linux-chaos-infrastructure` systemd service is `active` and `CONNECTED`.

Linux DNS error fails because port 53 is already in use

`systemd-resolved` or `dnsmasq` commonly bind port `53`. Configure `DNS_PORT` to a free port \(for example, `1053`\) and update `/etc/resolv.conf` or the application config to use it, or stop the local resolver before running the fault.

Linux DNS error interceptor does not start because /tmp is mounted noexec

Remount `/tmp` with exec permissions for the duration of the experiment: `sudo mount /tmp -o remount,exec`. Restore the original mount options after the experiment if required by your security policy.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux DNS spoof](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-dns-spoof.md): Return spoofed IPs instead of failures.
- [Linux network loss](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-loss.md): Drop packets entirely instead of failing DNS.
- [Linux API block](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-block.md): Block API responses through a proxy instead of DNS.

| [Previous Linux Disk I/O Stress](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-disk-io-stress.md) | [Next Linux DNS Spoof](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-dns-spoof.md) |

Last updated 12 days ago

Was this helpful?
```
dig +tries=1 +time=2 <one-of-HOST_NAMES>
getent hosts <one-of-HOST_NAMES>
```
```
dig +tries=1 +time=2 example.com
```
```bash
sudo journalctl -u linux-chaos-infrastructure -n 100 --no-pager
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Linux DNS error returns DNS failures for host names matching `HOST_NAMES` \(filtered by `MATCH_SCHEME`\) on the target Linux machine for `DURATION`, then restores normal DNS resolution. Queries that do not match are forwarded to `UPSTREAM_SERVER`. The fault runs through the Linux chaos infrastructure systemd service installed on the target VM.

Use Linux DNS error to test how a workload behaves during a partial or full DNS outage: whether the application surfaces clean resolution errors or hangs, whether DNS caching layers absorb the failure, whether retries amplify the outage, and whether monitoring detects the resolution failures within the alerting SLA.

Property

Value

**Fault ID**

`linux-dns-error`

**Target**

Linux hosts

**Failure type**

Network

**Chaos infrastructure**

Linux

**Supported environments**

All

**Reversible**

Yes. The fault removes its DNS redirect and interceptor when it ends.