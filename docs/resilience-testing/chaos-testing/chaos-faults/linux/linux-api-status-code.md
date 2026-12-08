---
title: "linux-api-status-code"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-api-status-code.md
depth: 4
in_degree: 5
out_degree: 10
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Error class handling:** When matching responses return `STATUS_CODE`, do callers do the right thing \(retry on `5xx`, give up on `4xx`\)?
- **Rate-limit simulation:** Return `429 Too Many Requests` with a `Retry-After` body to validate back-off behavior.
- **Content filtering:** Return `404 Not Found` for specific paths to confirm callers honor "missing resource" semantics.
- **Monitoring fidelity:** Do alerts on the chosen status-code class fire within the alerting SLA?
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

Configure the following tunables when you add Linux API status code to an experiment in Chaos Studio.

**Chaos**

Tunable

Description

Default

`DURATION`

Total duration of the fault. Accepts `[hours]h[minutes]m[seconds]s` format.

`30s`

`STATUS_CODE`

HTTP status code to return for matching API calls.

`404`

`RESPONSE_BODY`

Optional body string to return with `STATUS_CODE`. Leave empty to keep the original body.

`""`

`TARGET_SERVICE_PORT`

Port of the application \(ingress\) or upstream service \(egress\) to intercept.

`80`

`PROXY_PORT`

Port on which the local proxy listens.

`20000`

`NETWORK_INTERFACE`

Network interface used for ingress redirection.

`eth0`

**Request filters \(combine as needed\)**

`PATH_FILTER`

API path glob to match.

`""`

`HEADERS_FILTERS`

HTTP headers filter.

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

The fault adds an iptables redirect that routes `TARGET_SERVICE_PORT` traffic through the local proxy on `PROXY_PORT` for `DURATION`. Matching API responses are replaced with `STATUS_CODE` \(and `RESPONSE_BODY` when set\). On exit, the iptables redirect and proxy are removed.
- Matching API calls return `STATUS_CODE` \(with the optional `RESPONSE_BODY`\) for the duration of the fault.
- Non-matching calls pass through to the original destination unchanged.
- Callers react per the status-code class: `5xx` typically triggers retries, `4xx` typically does not.
- After the duration ends, the iptables redirect is removed and the proxy stops; responses pass through unchanged.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Caller error rate:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on caller counters for the chosen status-code class.
- **Retry behavior:** Use a Prometheus probe on retry counters.
- **End-to-end availability:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint.
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Send a matching request from the VM.
The response should report `STATUS_CODE` \(and `RESPONSE_BODY` if configured\) during the chaos window.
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
- **Single status code per run:** Each fault run uses one `STATUS_CODE`. Combine multiple experiments to test mixed responses.
- **Body replacement is optional:** Leaving `RESPONSE_BODY` empty preserves the upstream body with the new status; the combination may break Content-Length-sensitive callers.
- **HTTPS requires certificates** for matching and rewriting HTTPS traffic.
- **Single VM scope:** Each fault run targets one VM.
- `/tmp`**exec required.**
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux API status code does not change any status

Verify `PATH_FILTER` and `METHODS` match your test traffic. For HTTPS endpoints, set `HTTPS_ENABLED=true` and provide `HTTPS_ROOT_CERT_FILE`. Confirm the iptables redirect with `sudo iptables -t nat -L -n -v`.

Linux API status code causes Content-Length mismatch errors in callers

When `RESPONSE_BODY` is empty, the upstream body and `Content-Length` pass through with the new status. If callers complain about length mismatches, set `RESPONSE_BODY` to a small string that matches the expected `Content-Type`.

Linux API status code override persists after the experiment ends

If the iptables redirect was not removed, inspect with `sudo iptables -t nat -L -n -v` and delete the rule. Kill any orphan proxy on `PROXY_PORT`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux API block](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-block.md): Block matching API calls \(returns the configured status code, similar to status code\).
- [Linux API modify body](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-modify-body.md): Override the body without changing the status code.
- [Linux API modify header](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-modify-header.md): Override headers without changing the status code.

| [Previous Linux API Modify Header](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-modify-header.md) | [Next Linux CPU Stress](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-cpu-stress.md) |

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

Linux API status code starts a local proxy on the target Linux machine, redirects traffic to/from `TARGET_SERVICE_PORT` through the proxy on `PROXY_PORT`, and overrides matching API responses with `STATUS_CODE` \(and optionally `RESPONSE_BODY`\) for `DURATION`. Filters and HTTPS interception controls mirror [Linux API block](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-block.md). The fault runs through the Linux chaos infrastructure systemd service installed on the target VM.

Use Linux API status code to test how callers handle specific error responses: whether they retry safely on `5xx`, give up on `4xx`, parse the override body correctly, and whether monitoring detects the elevated error rate within the alerting SLA.

Property

Value

**Fault ID**

`linux-api-status-code`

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