---
title: "linux-api-modify-header"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-api-modify-header.md
depth: 4
in_degree: 2
out_degree: 9
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Authentication failures:** When `Authorization` is replaced with a stale token, do upstream services return clean `401`s?
- **Content negotiation:** Replace `Accept` or `Content-Type` to drive different code paths in the dependent service.
- **Cache headers:** Override `Cache-Control` or `ETag` to validate cache-validation behavior.
- **Monitoring fidelity:** Do alerts on authentication failures, content-type mismatches, and downstream errors fire within the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Linux chaos infrastructure installed:** The `linux-chaos-infrastructure` systemd service is `active` on the target VM and the infrastructure is in `CONNECTED` state. Go to [Linux chaos infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/linux.md) to install it.
- **Target service port reachable:** `TARGET_SERVICE_PORT` is the port the application listens on \(ingress\) or the upstream service port \(egress\).
- **Proxy port free:** `PROXY_PORT` \(default `20000`\) is not bound by another process.
- **HTTPS material if**`HTTPS_ENABLED=true`**:** Provide a CA bundle in `HTTPS_ROOT_CERT_FILE`.
- `/tmp`**is exec-mountable.**

### PermissionsDirect link to heading(permissions)

The fault is classified as an **Advanced** Linux fault. The fault requires the Linux chaos infrastructure systemd service to run with the root user and root user group on the target VM so it can install iptables redirects and bind the proxy port. No cloud credentials are needed.

Go to [Linux fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/linux/permissions.md) for the combined permissions that cover every Linux fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Linux API modify header to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`HEADERS_MAP`

JSON map of header keys to override and the new values \(for example, `{"Authorization":"Bearer stale","Cache-Control":"no-cache"}`\).

**Chaos**

`DURATION`

Total duration of the fault. Accepts `[hours]h[minutes]m[seconds]s` format.

`30s`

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

Direction of data to modify. Accepts `request`, `response`, or `both`.

`both`

**Request filters \(combine as needed\)**

`PATH_FILTER`

API path glob to match.

`""`

`HEADERS_FILTERS`

HTTP headers filter \(used to match traffic, distinct from `HEADERS_MAP`\).

`""`

`METHODS`

Comma-separated HTTP methods to match.

`""`

**Direction and source/destination filters**

`SERVICE_DIRECTION`

`ingress` or `egress`.

`ingress`

`SOURCE_HOSTS`

Comma-separated source host names \(ingress only\).

`""`

`SOURCE_IPS`

Comma-separated source IPs \(ingress only\).

`""`

`DESTINATION_HOSTS`

Comma-separated destination host names \(egress only\).

`""`

`DESTINATION_IPS`

Comma-separated destination IPs \(egress only\).

`""`

`DESTINATION_PORTS`

Comma-separated destination ports \(egress only\).

`""`

**HTTPS interception \(egress\)**

`HTTPS_ENABLED`

Enable HTTPS interception.

`false`

`HTTPS_ROOT_CERT_FILE`

Path to the root CA bundle.

`""`

`CUSTOM_CERTIFICATES`

Base64-encoded custom certificates.

`""`

The fault also supports the [common tunables](../../../../resilience-testing/chaos-testing/chaos-faults/common-tunables.md) shared by every fault.
* * *

## How the fault worksDirect link to heading(how-the-fault-works)

The fault adds an iptables redirect that routes `TARGET_SERVICE_PORT` traffic through the local proxy on `PROXY_PORT` for `DURATION`. Matching API calls have header values replaced per `HEADERS_MAP` \(in `DATA_DIRECTION`\) before being forwarded. On exit, the iptables redirect and proxy are removed.
- Headers listed in `HEADERS_MAP` are replaced with the configured values on matching API calls.
- Headers not in `HEADERS_MAP` pass through unchanged.
- The status code and body are unchanged unless paired with [Linux API status code](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-status-code.md) or [Linux API modify body](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-modify-body.md).
- After the duration ends, the iptables redirect is removed and the proxy stops; headers pass through unchanged.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Authentication failures:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on `401`/`403` counters.
- **Cache hit ratio:** Use a Prometheus probe on cache-hit-ratio metrics when overriding cache headers.
- **End-to-end behavior:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Send a matching request from the VM.
The response headers should reflect the overrides in `HEADERS_MAP` during the chaos window.
2. Inspect iptables redirects.
3. Inspect Linux chaos infrastructure logs.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The fault removes the iptables redirect and stops the proxy when `DURATION` elapses.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also removes the redirect and stops the proxy.
- **Manual recovery:** If the redirect survives an abort, inspect with `sudo iptables -t nat -L -n -v` and delete the rule; kill the proxy on `PROXY_PORT`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Header replacement, not addition:** `HEADERS_MAP` replaces existing headers. To add headers that do not yet exist, the proxy still injects them as the new value.
- **Authentication contracts:** Replacing `Authorization` may break TLS-bound or signed requests if the upstream verifies the signature against original headers.
- **HTTPS requires certificates** for matching and rewriting HTTPS traffic.
- **Single VM scope:** Each fault run targets one VM.
- `/tmp`**exec required.**
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux API modify header does not modify any header

Verify `HEADERS_MAP` is valid JSON and `PATH_FILTER`/`METHODS` match your test traffic. For HTTPS endpoints, set `HTTPS_ENABLED=true` and provide `HTTPS_ROOT_CERT_FILE`.

Linux API modify header fails with a HEADERS\_MAP parsing error

`HEADERS_MAP` must be a single-line valid JSON object such as `{"Header-Name":"value"}`. Validate with `jq` before running the fault.

Linux API modify header overrides persist after the experiment ends

If the iptables redirect was not removed, inspect with `sudo iptables -t nat -L -n -v` and delete the rule. Kill any orphan proxy on `PROXY_PORT`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux API modify body](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-modify-body.md): Override the body instead of headers.
- [Linux API status code](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-status-code.md): Change the status code \(and optionally the body\).
- [Linux API block](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-block.md): Block requests entirely instead of modifying headers.

| [Previous Linux API Modify Body](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-modify-body.md) | [Next Linux API Status Code](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-status-code.md) |

Last updated 12 days ago

Was this helpful?
```bash
curl -i http://localhost:<TARGET_SERVICE_PORT><PATH_FILTER-example>
```
```bash
sudo iptables -t nat -L -n -v | grep <PROXY_PORT>
```
```bash
sudo journalctl -u linux-chaos-infrastructure -n 100 --no-pager
```

---

For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

Linux API modify header starts a local proxy on the target Linux machine, redirects traffic to/from `TARGET_SERVICE_PORT` through the proxy on `PROXY_PORT`, and replaces header values in matching API calls with the keys/values defined in `HEADERS_MAP` for `DURATION`. `DATA_DIRECTION` chooses whether to modify the `request`, `response`, or `both`. Filters and HTTPS interception controls mirror [Linux API block](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-block.md). The fault runs through the Linux chaos infrastructure systemd service installed on the target VM.

Use Linux API modify header to test how callers handle altered headers: whether authentication breaks with invalid tokens, whether content-type changes affect parsing, whether cache headers cause stale or missed cache lookups, and whether monitoring detects the resulting errors within the alerting SLA.

Property

Value

**Fault ID**

`linux-api-modify-header`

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