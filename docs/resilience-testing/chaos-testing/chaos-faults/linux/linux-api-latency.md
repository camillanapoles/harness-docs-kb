---
title: "linux-api-latency"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-api-latency.md
depth: 4
in_degree: 2
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Caller timeouts:** When the API takes `LATENCY` longer than usual, do callers honor their own timeouts cleanly?
- **Thread-pool starvation:** Do upstream worker pools back up when responses get slow?
- **Retry storms:** Do retries amplify the slow traffic, or do exponential backoff and jitter contain it?
- **Monitoring fidelity:** Do alerts on end-to-end p99, queue depth, and timeout counters fire within the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Linux chaos infrastructure installed:** The `linux-chaos-infrastructure` systemd service is `active` on the target VM and the infrastructure is in `CONNECTED` state. Go to [Linux chaos infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/linux.md) to install it.
- **Target service port reachable:** `TARGET_SERVICE_PORT` is the port the application listens on \(ingress\) or the upstream service port \(egress\).
- **Proxy port free:** `PROXY_PORT` \(default `20000`\) is not bound by another process on the target VM.
- **HTTPS material if**`HTTPS_ENABLED=true`**:** Provide a CA bundle in `HTTPS_ROOT_CERT_FILE` and additional certificates in `CUSTOM_CERTIFICATES`.
- `/tmp`**is exec-mountable:** Verify with `findmnt -l | grep noexec | grep /tmp`. If `/tmp` is mounted `noexec`, remount with `sudo mount /tmp -o remount,exec`.

### PermissionsDirect link to heading(permissions)

The fault is classified as an **Advanced** Linux fault. The fault requires the Linux chaos infrastructure systemd service to run with the root user and root user group on the target VM so it can install iptables redirects and bind the proxy port. No cloud credentials are needed.

Go to [Linux fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/linux/permissions.md) for the combined permissions that cover every Linux fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Linux API latency to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`DURATION`

Total duration of the fault. Accepts `[hours]h[minutes]m[seconds]s` format.

`30s`

`LATENCY`

Latency to inject per matching request \(for example, `2s`, `500ms`\).

`2s`

`TARGET_SERVICE_PORT`

Port of the application \(ingress\) or upstream service \(egress\) to intercept.

`80`

`PROXY_PORT`

Port on which the local proxy listens.

`20000`

`NETWORK_INTERFACE`

Network interface used for ingress redirection.

`eth0`

`DATA_DIRECTION`

Direction of data to delay. Accepts `request`, `response`, or `both`.

`both`

**Request filters \(combine as needed\)**

`PATH_FILTER`

API path glob to match. Leave empty to match all paths.

`""`

`HEADERS_FILTERS`

HTTP headers filter \(comma-separated `Header=value` pairs\).

`""`

`METHODS`

Comma-separated HTTP methods to match.

`""`

**Direction and source/destination filters**

`SERVICE_DIRECTION`

`ingress` \(delay requests arriving at the VM\) or `egress` \(delay requests leaving the VM\).

`ingress`

`SOURCE_HOSTS`

Comma-separated source host names to match \(ingress only\).

`""`

`SOURCE_IPS`

Comma-separated source IPs to match \(ingress only\).

`""`

`DESTINATION_HOSTS`

Comma-separated destination host names to match \(egress only\).

`""`

`DESTINATION_IPS`

Comma-separated destination IPs to match \(egress only\).

`""`

`DESTINATION_PORTS`

Comma-separated destination ports for egress traffic.

`""`

**HTTPS interception \(egress\)**

`HTTPS_ENABLED`

Enable HTTPS interception. Required for matching HTTPS traffic by `PATH_FILTER`, headers, or methods.

`false`

`HTTPS_ROOT_CERT_FILE`

Path to the root CA bundle used by the proxy to terminate egress HTTPS.

`""`

`CUSTOM_CERTIFICATES`

Base64-encoded custom certificates added to the proxy trust store.

`""`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault adds an iptables redirect on `NETWORK_INTERFACE` that routes `TARGET_SERVICE_PORT` traffic through the local proxy on `PROXY_PORT` for `DURATION`. Matching requests are held by `LATENCY` \(in `DATA_DIRECTION`\) before being forwarded; non-matching requests pass through unchanged. On exit, the iptables redirect and proxy are removed.
- Matching API calls take `LATENCY` longer than usual for the duration of the fault.
- Callers see slower responses; tail latency \(`p99`\) shifts upward by approximately `LATENCY`.
- Callers with shorter timeouts than `LATENCY` see clean timeout errors.
- After the duration ends, the iptables redirect is removed and the proxy stops; traffic resumes its original path with no added latency.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **End-to-end latency:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on application p95/p99 metrics.
- **Caller timeout counters:** Use a Prometheus probe on caller timeout/connection-error counters.
- **HTTP probe:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint that exercises the slowed API.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Send a matching request from the VM.
Latency should rise by approximately `LATENCY` during the chaos window.
2. Inspect iptables redirects.
3. Inspect Linux chaos infrastructure logs.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The fault removes the iptables redirect and stops the proxy when `DURATION` elapses.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also removes the redirect and stops the proxy.
- **Manual recovery:** If the redirect survives an abort, inspect with `sudo iptables -t nat -L -n -v` and delete the rule added by the fault; kill the proxy with `sudo lsof -i :<PROXY_PORT>` followed by `sudo kill <pid>`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **HTTP/3 \(QUIC\) not intercepted.**
- **HTTPS requires certificates:** Without `HTTPS_ROOT_CERT_FILE`, HTTPS traffic cannot be matched on path/header/method.
- **Single VM scope:** Each fault run targets one VM.
- **Per-request delay:** `LATENCY` is applied per matching request; high-request-rate workloads accumulate large delays.
- `/tmp`**exec required.**
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux API latency does not slow any request

Verify `PATH_FILTER`, `METHODS`, and `HEADERS_FILTERS` match your test traffic. For HTTPS endpoints, set `HTTPS_ENABLED=true` and provide `HTTPS_ROOT_CERT_FILE`. Confirm the iptables redirect is in place with `sudo iptables -t nat -L -n -v`.

Linux API latency fails because the proxy port is already in use

`PROXY_PORT` \(default `20000`\) conflicted with another listener. Change `PROXY_PORT` to a free port and re-run.

Linux API latency persists after the experiment ends

If the iptables redirect was not removed, inspect with `sudo iptables -t nat -L -n -v` and delete the rule added by the fault. Kill any orphan proxy on `PROXY_PORT`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux API block](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-block.md): Block requests entirely instead of delaying them.
- [Linux API status code](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-status-code.md): Change the status code without adding latency.
- [Linux network latency](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-network-latency.md): Delay at the network layer instead of the application layer.

| [Previous Linux API Block](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-block.md) | [Next Linux API Modify Body](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-modify-body.md) |

Last updated 12 days ago

Was this helpful?
```bash
curl -w '%{time_total}\n' -o /dev/null -s http://localhost:<TARGET_SERVICE_PORT><PATH_FILTER-example>
```
```bash
sudo iptables -t nat -L -n -v | grep <PROXY_PORT>
```
```bash
sudo journalctl -u linux-chaos-infrastructure -n 100 --no-pager
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Linux API latency starts a local proxy on the target Linux machine, redirects traffic to/from `TARGET_SERVICE_PORT` through the proxy on `PROXY_PORT`, and adds `LATENCY` of delay to matching API requests for `DURATION`. `DATA_DIRECTION` chooses whether the delay is applied to the `request`, `response`, or `both`. Filters and HTTPS interception controls mirror [Linux API block](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-block.md). The fault runs through the Linux chaos infrastructure systemd service installed on the target VM.

Use Linux API latency to test how callers behave when an API gets slow: whether they honor their own timeouts, whether retries amplify the delay, whether thread pools exhaust, and whether monitoring detects the elevated tail latency within the alerting SLA.

Property

Value

**Fault ID**

`linux-api-latency`

**Target**

A service on Linux hosts

**Failure type**

HTTP and API

**Chaos infrastructure**

Linux

**Supported environments**

All

**Reversible**

Yes. The fault removes its proxy and redirect when it ends.