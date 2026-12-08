---
title: "linux-api-modify-body"
path: /resilience-testing/chaos-testing/chaos-faults/linux/linux-api-modify-body.md
depth: 4
in_degree: 4
out_degree: 11
images_b64: 0
---
## Use casesDirect link to heading(use-cases)

Run the fault when you want to answer questions such as:
- **Body validation:** When `RESPONSE_BODY` substitutes an unexpected payload, do callers validate it cleanly or crash?
- **PII redaction:** Substitute redacted strings to verify the application does not leak sensitive data through logs or downstream calls.
- **Stub responses:** Inject a fixed payload to exercise downstream paths without changing the upstream service.
- **Monitoring fidelity:** Do alerts on schema-validation failures and business-metric anomalies fire within the alerting SLA?
* * *

## Before you beginDirect link to heading(before-you-begin)
- **Linux chaos infrastructure installed:** The `linux-chaos-infrastructure` systemd service is `active` on the target VM and the infrastructure is in `CONNECTED` state. Go to [Linux chaos infrastructure](../../../../resilience-testing/chaos-testing/infrastructure/linux.md) to install it.
- **Target service port reachable:** `TARGET_SERVICE_PORT` is the port the application listens on \(ingress\) or the upstream service port \(egress\).
- **Proxy port free:** `PROXY_PORT` \(default `20000`\) is not bound by another process.
- **HTTPS material if**`HTTPS_ENABLED=true`**:** Provide a CA bundle in `HTTPS_ROOT_CERT_FILE` and additional certificates in `CUSTOM_CERTIFICATES`.
- `/tmp`**is exec-mountable.**

### PermissionsDirect link to heading(permissions)

The fault is classified as an **Advanced** Linux fault. The fault requires the Linux chaos infrastructure systemd service to run with the root user and root user group on the target VM so it can install iptables redirects and bind the proxy port. No cloud credentials are needed.

Go to [Linux fault permissions](../../../../resilience-testing/chaos-testing/chaos-faults/linux/permissions.md) for the combined permissions that cover every Linux fault.
* * *

## Fault tunablesDirect link to heading(fault-tunables)

Configure the following tunables when you add Linux API modify body to an experiment in Chaos Studio.

**Required**

Tunable

Description

Default

`RESPONSE_BODY`

Body string used to overwrite matching request or response payloads.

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

The fault adds an iptables redirect that routes `TARGET_SERVICE_PORT` traffic through the local proxy on `PROXY_PORT` for `DURATION`. Matching API calls have their body \(per `DATA_DIRECTION`\) overwritten with `RESPONSE_BODY` before being forwarded. On exit, the iptables redirect and proxy are removed.
- Matching API calls deliver `RESPONSE_BODY` in place of the real body \(or in addition to the real body, depending on `DATA_DIRECTION`\).
- Body schema validators in dependent code fire if the new body does not match the expected schema.
- Status code and headers are unchanged unless paired with [Linux API status code](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-status-code.md) or [Linux API modify header](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-modify-header.md).
- After the duration ends, the iptables redirect is removed and the proxy stops; bodies pass through unchanged.

### Signals to watchDirect link to heading(signals-to-watch)

Attach [resilience probes](../../../../resilience-testing/chaos-testing/probes.md) to assert each layer:
- **Validation errors:** Use a [Prometheus probe](../../../../resilience-testing/chaos-testing/probes/apm-probes.md) on body-validation or schema-mismatch counters.
- **End-to-end behavior:** Use an [HTTP probe](../../../../resilience-testing/chaos-testing/probes/http-probe.md) on a user-visible endpoint.
- **Business metrics:** Use a Prometheus probe on a business-level success metric \(orders accepted, payments completed\).
* * *

## Verify the fault effectDirect link to heading(verify-the-fault-effect)

While the experiment is running, confirm the fault takes effect and then clears:
1. Send a matching request from the VM.
The response body should equal `RESPONSE_BODY` during the chaos window.
2. Inspect iptables redirects.
3. Inspect Linux chaos infrastructure logs.
* * *

## Recovery and cleanupDirect link to heading(recovery-and-cleanup)

The fault reverts its change automatically when it ends. Observe the following cases:
- **End of duration:** The fault removes the iptables redirect and stops the proxy when `DURATION` elapses.
- **Abort the experiment early:** Stopping the experiment from Chaos Studio also removes the redirect and stops the proxy.
- **Manual recovery:** If the redirect survives an abort, inspect with `sudo iptables -t nat -L -n -v` and delete the rule; kill the proxy with `sudo lsof -i :<PROXY_PORT>` followed by `sudo kill <pid>`.
* * *

## LimitationsDirect link to heading(limitations)

The fault is not appropriate in the following scenarios:
- **Body replacement, not patch:** `RESPONSE_BODY` overwrites the body entirely; partial JSON patches are not supported.
- **Content-Length:** The proxy updates `Content-Length` to match `RESPONSE_BODY`. Chunked encodings are handled but very large bodies may incur overhead.
- **HTTPS requires certificates** for matching by path/header/method.
- **Single VM scope:** Each fault run targets one VM.
- `/tmp`**exec required.**
* * *

## TroubleshootingDirect link to heading(troubleshooting)

Linux API modify body does not modify any body

Verify `PATH_FILTER` and `METHODS` match your test traffic. For HTTPS endpoints, set `HTTPS_ENABLED=true` and provide `HTTPS_ROOT_CERT_FILE`. Confirm the iptables redirect is in place with `sudo iptables -t nat -L -n -v`.

Linux API modify body causes Content-Length mismatch errors in callers

The proxy updates `Content-Length` to match `RESPONSE_BODY`. If callers still see length errors, they may be parsing chunked responses; ensure `RESPONSE_BODY` is valid for the target `Content-Type`.

Linux API modify body changes persist after the experiment ends

If the iptables redirect was not removed, inspect with `sudo iptables -t nat -L -n -v` and delete the rule. Kill any orphan proxy on `PROXY_PORT`.
* * *

## Related faultsDirect link to heading(related-faults)

The following faults test related failure paths:
- [Linux API modify header](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-modify-header.md): Override headers instead of the body.
- [Linux API status code](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-status-code.md): Change the status code \(and optionally the body\).
- [Linux JVM modify return](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-jvm-modify-return.md): Override method return values inside the JVM instead of at the HTTP layer.

| [Previous Linux API Latency](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-latency.md) | [Next Linux API Modify Header](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-modify-header.md) |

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

Linux API modify body starts a local proxy on the target Linux machine, redirects traffic to/from `TARGET_SERVICE_PORT` through the proxy on `PROXY_PORT`, and overwrites the request or response body with `RESPONSE_BODY` for matching API calls for `DURATION`. `DATA_DIRECTION` chooses whether to modify the `request`, `response`, or `both`. Filters and HTTPS interception controls mirror [Linux API block](../../../../resilience-testing/chaos-testing/chaos-faults/linux/linux-api-block.md). The fault runs through the Linux chaos infrastructure systemd service installed on the target VM.

Use Linux API modify body to test how callers handle unexpected payloads: whether body validation catches malformed data, whether response parsers crash or recover, whether PII redaction works correctly, and whether monitoring detects the unexpected data within the alerting SLA.

Property

Value

**Fault ID**

`linux-api-modify-body`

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