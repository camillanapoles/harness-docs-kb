---
title: "linux-dns-spoof"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-dns-spoof.md
depth: 4
in_degree: 3
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **TLS pinning:** When a real host name resolves to an attacker-controlled IP, does the TLS layer reject the connection cleanly?
- **Host header validation:** Does the destination service reject requests with mismatched Host headers?
- **Dependency redirection:** Can you route the application to a stub server by spoofing only one dependency without touching the rest of the config?
- **Cache absorption:** Do local DNS caches absorb the spoofed answer for the cache TTL, and is the recovery behavior acceptable?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Linux chaos infrastructure installed:** The `linux-chaos-infrastructure` systemd service is `active` on the target VM and the infrastructure is in `CONNECTED` state. Go to [Linux chaos infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/linux.md) to install it.
- **Spoof map prepared:** `SPOOF_MAP` is a valid JSON object mapping host names to spoofed IPs.
- **DNS interceptor port available:** `DNS_PORT` \(default `53`\) is not bound by another resolver on the target VM, or the fault is configured to coexist with a local resolver.
- `/tmp`**is exec-mountable:** The DNS interceptor binary executes from `/tmp`. Verify with `findmnt -l | grep noexec | grep /tmp`.

### PermissionsDirect link to heading(permissions)

The fault is classified as an **Advanced** Linux fault. The fault requires the Linux chaos infrastructure systemd service to run with the root user and root user group on the target VM so it can bind the DNS interceptor port and rewrite resolution. No cloud credentials are needed.

Go to [Linux fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/linux/permissions.md) for the combined permissions that cover every Linux fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Linux DNS spoof to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`SPOOF_MAP`

JSON object mapping host names to spoofed IPv4 addresses \(for example, `{"example.com":"10.0.0.10","api.example.com":"10.0.0.11"}`\).

**Chaos**

`DURATION`

Total duration of the fault. Accepts `[hours]h[minutes]m[seconds]s` format \(for example, `30s`, `1m25s`, `1h3m2s`\).

`30s`

`UPSTREAM_SERVER`

Upstream DNS server used for forwarding queries that are not in `SPOOF_MAP`. Leave empty to use the system resolver.

`""`

`DNS_PORT`

Port on which the DNS interceptor listens for redirected queries.

`53`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault redirects DNS traffic on the target VM to a local interceptor on `DNS_PORT` for `DURATION`. Queries matching entries in `SPOOF_MAP` are answered with the mapped IPs; other queries are forwarded to `UPSTREAM_SERVER` \(or the system resolver\).
- Lookups for hosts in `SPOOF_MAP` return the mapped IP for the duration of the fault.
- Application clients connect to the spoofed IP \(which may be a stub server, a black hole, or any IP you choose\).
- Lookups for hosts not in the map continue to resolve normally via `UPSTREAM_SERVER`.
- After the duration ends, DNS redirection is removed and normal resolution resumes.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Spoofed resolution:** Use a [command probe](../../../../resilience-testing/chaos-testing/probes/command-probe.md) running `dig @127.0.0.1 -p <DNS_PORT> <host>` and assert the answer matches the spoofed IP.
- **TLS errors:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on application TLS-error counters.
- **End-to-end behavior:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint that depends on the spoofed hosts.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm DNS was spoofed and then restored:
1. Resolve a spoofed host.
The answer should match the spoofed IP during the chaos window and the real IP afterwards.
2. Resolve a non-spoofed host.
The answer should be the real IP throughout, confirming the filter is working.
3. Inspect Linux chaos infrastructure logs.
Look for the fault start, the parsed spoof map, and the fault end markers.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The fault removes the DNS redirect and stops the interceptor when `DURATION` elapses.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also removes the redirect.
- **Manual recovery:** If the redirect survives an abort, inspect with `sudo iptables -t nat -L -n -v` and remove rules added by the fault; kill the interceptor with `sudo pkill -f <interceptor-binary>` \(the binary name is recorded in the Linux chaos infrastructure logs\).
- **Cache purge:** Flush local DNS caches with `sudo systemd-resolve --flush-caches` or `sudo nscd -i hosts` if spoofed answers persist after the chaos window.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **IPv4 only:** `SPOOF_MAP` accepts IPv4 addresses; IPv6 \(`AAAA`\) responses are not spoofed.
- **Single VM scope:** Each fault run targets one VM \(the VM hosting the selected Linux chaos infrastructure\).
- **System resolver coexistence:** If a local resolver already binds port `53`, configure `DNS_PORT` to a free port.
- **TLS layer enforcement:** Spoofing DNS does not bypass TLS pinning; that is the intended observation for many use cases.
- **TTL-bound cache:** Previously resolved hosts may continue to resolve from local cache until the TTL expires.
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux DNS spoof does not spoof resolution

Confirm `SPOOF_MAP` is valid JSON and that clients are using the interceptor port \(`DNS_PORT`\). Flush local DNS caches \(`sudo systemd-resolve --flush-caches`\) and re-test. Verify the `linux-chaos-infrastructure` systemd service is `active` and `CONNECTED`.

Linux DNS spoof fails with a SPOOF\_MAP parsing error

`SPOOF_MAP` must be a single-line valid JSON object mapping host names to IPv4 addresses, such as `{"example.com":"10.0.0.10"}`. Validate with `jq` before running the fault.

Application connects during Linux DNS spoof but TLS fails

This is expected: the spoofed IP serves a different certificate \(or no certificate\). To stub the dependency end-to-end, terminate TLS on the spoofed IP with the same SAN as the real host name or test on plain HTTP/HTTPS without pinning.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux DNS error](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-dns-error.md): Fail DNS resolution instead of spoofing it.
- [Linux network loss](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-loss.md): Drop packets entirely instead of redirecting them.
- [Linux API modify body](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-modify-body.md): Modify API responses through a proxy instead of redirecting endpoints.

| [Previous Linux DNS Error](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-dns-error.md) | [Next Linux FS Fill](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-fs-fill.md) |

Last updated 12 days ago

Was this helpful?
```
dig +short <host-in-SPOOF_MAP>
getent hosts <host-in-SPOOF_MAP>
```
```
dig +short example.com
```
```bash
sudo journalctl -u linux-chaos-infrastructure -n 100 --no-pager
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Linux DNS spoof resolves host names in `SPOOF_MAP` to the configured spoofed IP addresses on the target Linux machine for `DURATION`, then restores normal DNS resolution. Queries for hosts not in the map are forwarded to `UPSTREAM_SERVER`. The fault runs through the Linux chaos infrastructure systemd service installed on the target VM.

Use Linux DNS spoof to test how a workload behaves when DNS resolves to unexpected endpoints: whether the application connects, fails TLS verification, surfaces an authentication mismatch, or follows redirects safely. This is useful for validating mTLS pinning, host header validation, and dependency fault-injection tests where you need to route a real client to a stub server.

Property

Value

**Fault ID**

`linux-dns-spoof`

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